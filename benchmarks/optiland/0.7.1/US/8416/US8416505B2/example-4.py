"""US8416505B2/example-4: zoom lens, 11 elements, 4.41 to 88.38 mm, f/2.93 to 6.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21, d25
    1: (4.41, 2.93, 0.46, 14.39, 3.9, 0.41, 1.0, 0.51),
    2: (12.24, 4.55, 7.61, 8.3, 3.99, 6.19, 1.33, 0.55),
    3: (88.38, 6.71, 22.03, 0.54, 3.97, 13.44, 0.75, 0.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -8.60497e-04, -1.99413e-05, -2.00308e-06),
    14: (0.0, 4.63011e-05, -1.65346e-05, -2.22887e-06),
    21: (0.0, 1.86983e-03, -5.15517e-05, 1.14256e-06),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (29.605, 0.83, (1.801, 34.97)),  # 1
        (17.88, 3.0, (1.497, 81.54)),
        (188.328, 0.15, None),
        (19.808, 2.23, (1.497, 81.54)),
        (132.819, d5, None),  # 5
        (-117.028, 0.4, (1.883, 40.76)),
        (5.98, 2.47, None),
        (-16.68, 0.4, (1.72916, 54.68)),
        (17.12, 0.2, None),
        (11.441, 1.13, (1.94595, 17.98)),  # 10
        (72.766, d11, None),
        (INF, 0.66, None),  # 12: stop
        (5.494, 2.84, (1.58313, 59.38)),
        (-40.404, 0.63, None),
        (15.696, 0.4, (1.90366, 31.31)),  # 15
        (4.16, 3.14, (1.51633, 64.14)),
        (-8.145, d17, None),
        (-4.424, 0.4, (1.51633, 64.14)),
        (19.387, d19, None),
        (33.604, 3.04, (1.53071, 55.6)),  # 20
        (-6.305, d21, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8416505B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
