"""Run a reproducible numerical kinetics comparison and export reports."""
import argparse
import csv
import json
from pathlib import Path
from kinetics import simulate, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--initial', type=float, default=1.0)
    parser.add_argument('--rate', type=float, default=0.2)
    parser.add_argument('--duration', type=float, default=10.0)
    parser.add_argument('--steps', type=int, default=100)
    parser.add_argument('--output', default='results')
    args = parser.parse_args()
    try:
        curves = {m: simulate(args.initial, args.rate, args.duration, args.steps, m)
                  for m in ('euler', 'rk4')}
        summary = {m: errors(rows) for m, rows in curves.items()}
        out = Path(args.output)
        out.mkdir(parents=True, exist_ok=True)
        for method, rows in curves.items():
            with (out / (method + '.csv')).open('w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
        (out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
        # Standalone SVG: exact solution and the two numerical estimates.
        svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="480" viewBox="0 0 800 480">',
               '<rect width="800" height="480" fill="white"/>',
               '<g font-family="sans-serif" fill="#172033">',
               '<text x="60" y="30" font-size="22">First-order reaction: A → B</text>',
               '<path d="M60 65 V400 H750" stroke="#64748b" fill="none"/>',
               '<text x="340" y="460">Time (s)</text>',
               '<text x="60" y="55">[A] (mol/L)</text>']
        for j in range(6):
            x = 60 + 690*j/5
            y = 400 - 320*j/5
            svg += [f'<text x="{x}" y="420" text-anchor="middle">{args.duration*j/5:.2g}</text>',
                    f'<text x="52" y="{y}" text-anchor="end">{(args.initial or 1)*j/5:.2g}</text>']
        for label, rows, key, color, dash, ly in [
            ('Exact', curves['rk4'], 'exact_a', '#111827', '', 80),
            ('Euler', curves['euler'], 'a', '#ea580c', '5 4', 100),
            ('RK4', curves['rk4'], 'a', '#2563eb', '2 3', 120)]:
            points = ' '.join(f"{60+690*r['time_s']/(args.duration or 1):.3f},{400-320*r[key]/(args.initial or 1):.3f}" for r in rows)
            svg.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')
            svg.append(f'<text x="620" y="{ly}" fill="{color}">{label}</text>')
        svg.append('</g></svg>')
        (out / 'comparison.svg').write_text('\n'.join(svg), encoding='utf-8')
        print(json.dumps(summary, indent=2))
        print(f'Reports saved to {out.resolve()}')
    except (ValueError, OSError) as error:
        parser.exit(1, f'Error: {error}\n')


if __name__ == '__main__':
    main()
