"""US8896932B2/embodiment-3: zoom lens, 13 elements, 56.6 to 291 mm, f/4.11 to 6.31. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d10, d24
    1: (56.6, 4.11, 5.0, 41.086, 43.812813),
    2: (151.8, 4.82, 39.779, 18.664, 56.439785),
    3: (291.0, 6.31, 47.242, 1.0, 83.474873),
}


def rows(d5, d10, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (91.105, 5.253, (1.618, 63.39)),  # 1
        (-2630.06, 0.15, None),
        (79.093, 2.198, (1.90366, 31.32)),
        (45.902, 7.0, (1.48749, 70.44)),
        (516.215, d5, None),  # 5
        (-230.97, 1.1, (1.7433, 49.22)),
        (22.067, 3.003, (1.92286, 20.88)),
        (49.229, 3.374, None),
        (-48.394, 1.1, (1.834, 37.34)),
        (390.797, d10, None),  # 10
        (31.812, 4.575, (1.497, 81.61)),
        (-85.256, 0.15, None),
        (57.578, 2.5, (1.618, 63.39)),
        (-500.0, 1.5, None),
        (INF, 0.5, None),  # 15: stop
        (32.561, 2.144, (1.497, 81.61)),
        (114.513, 1.453, None),
        (-69.713, 1.0, (1.84666, 23.78)),
        (176.408, 15.504, None),
        (69.529, 2.991, (1.69895, 30.05)),  # 20
        (-20.879, 0.7, (1.834, 37.34)),
        (20.0, 6.486, None),
        (33.895, 2.5, (1.6398, 34.57)),
        (-196.93, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896932B2/embodiment-3")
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
