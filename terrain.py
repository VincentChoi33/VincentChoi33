"""Generate the profile's synthetic terrain trace with the standard library."""

from math import cos, exp, sin
from pathlib import Path


def elevation(x: float, y: float) -> float:
    """A pair of offset ridges and a broad saddle in normalized coordinates."""
    ridge = 0.64 + 0.065 * sin(6 * y)
    return (
        1.05 * exp(-(((x - ridge) / 0.13) ** 2 + ((y - 0.40) / 0.34) ** 2))
        + 0.60 * exp(-(((x - 0.88) / 0.12) ** 2 + ((y - 0.63) / 0.25) ** 2))
        + 0.25 * exp(-(((x - 0.45) / 0.07) ** 2 + ((y - 0.68) / 0.20) ** 2))
        + 0.045 * sin(26 * x + 3 * y) * cos(12 * y - 8 * x)
    )


def render() -> str:
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 336" role="img" aria-labelledby="title desc">',
        '<title id="title">HandY Choi — Robotics and computer vision</title>',
        '<desc id="desc">Synthetic terrain drawn as stacked horizontal profiles. An orange line highlights one cross-section.</desc>',
        '<rect width="1200" height="336" fill="#101e23"/>',
    ]
    for i in range(44):
        y = i / 43
        points = []
        for j in range(146):
            x = 0.365 + j * 0.0052
            u = x * 1200 - 137 * y + 26
            v = 193 + 150 * y - 174 * elevation(x, y) - 48 * (x - 0.4)
            points.append(f"{u:.1f},{v:.1f}")
        ink = "#ff985e" if i == 19 else "#a0cdc6"
        width = 3.3 if i == 19 else 1.1
        alpha = 1 if i == 19 else 0.32 + 0.54 * sin(2.8 * y)
        svg.append(
            f'<path d="M{" ".join(points)} V360 H{points[0].split(",")[0]} Z" fill="#101e23"/>'
            f'<polyline points="{" ".join(points)}" fill="none" '
            f'stroke="{ink}" stroke-opacity="{alpha:.2f}" stroke-width="{width}"/>'
        )
    svg.extend(
        [
            '<path d="M56 54H94" stroke="#ff985e" stroke-width="5"/>',
            '<g font-family="Arial, Helvetica, sans-serif">',
            '<text x="52" y="150" fill="#faf4e6" font-size="74" font-weight="700" letter-spacing="-3">HandY Choi</text>',
            '<text x="56" y="202" fill="#bad4d0" font-size="27">Robotics &amp; computer vision</text>',
            "</g>",
            '<text x="56" y="293" fill="#ffab78" font-family="monospace" font-size="17" letter-spacing="2">VINCENTCHOI33</text>',
            "</svg>",
        ]
    )
    return "\n".join(svg) + "\n"


if __name__ == "__main__":
    (Path(__file__).resolve().parent / "assets" / "terrain.svg").write_text(
        render(), encoding="utf-8"
    )
