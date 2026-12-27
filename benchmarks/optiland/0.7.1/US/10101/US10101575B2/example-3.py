"""US10101575B2/example-3: zoom lens, 9 elements, 1.15 to 1.4 mm, f/6.21 to 7.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d11, d15, d27
    1: (1.15, 6.21, 0.31, 1.72, -0.09772),
    2: (1.4, 7.49, 1.71, 0.32, -0.688197),
}


def rows(d11, d15, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.35, (1.883, 40.76)),  # 1
        (1.148, 0.85, None),
        (INF, 0.4, (1.521, 65.12)),
        (INF, 0.2, None),
        (-3.309, 1.7, (1.58144, 40.75)),  # 5
        (-2.474, 0.3, None),
        (6.028, 0.8, (1.51742, 52.43)),
        (-1.255, 0.3, (1.95906, 17.47)),
        (-1.91, 0.05, None),
        (INF, 0.03, None),  # 10: stop
        (INF, d11, None),
        (INF, 0.3, (1.7725, 49.6)),
        (1.089, 0.55, (1.72825, 28.46)),
        (3.739, 0.1, None),
        (INF, d15, None),  # 15
        (4.574, 1.15, (1.816, 46.62)),
        (-6.626, 0.05, None),
        (3.758, 1.53, (1.618, 63.33)),
        (-2.858, 0.35, (1.95906, 17.47)),
        (6.853, 0.09, None),  # 20
        (INF, 0.1, None),
        (INF, 0.4, (1.523, 58.59)),
        (INF, 0.76, None),
        (INF, 0.75, (1.51633, 64.14)),
        (INF, 0.01, (1.513, 64.01)),  # 25
        (INF, 0.65, (1.5051, 63.26)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10101575B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
