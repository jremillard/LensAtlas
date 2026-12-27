"""US8416505B2/example-2: zoom lens, 11 elements, 4.33 to 70.64 mm, f/2.87 to 5.74. Optiland 0.7.1.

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
    1: (4.33, 2.87, 0.46, 15.8, 3.37, 0.72, 1.7, 0.5),
    2: (13.24, 4.44, 8.08, 7.6, 3.75, 6.24, 2.2, 0.54),
    3: (70.64, 5.74, 21.66, 0.54, 3.92, 10.69, 1.5, 0.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -8.87758e-04, -1.88845e-05, -2.83426e-06),
    14: (0.0, 1.44309e-04, -2.85426e-05, -2.32488e-06),
    21: (0.0, 1.22391e-03, -1.76446e-05, 6.07832e-07),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (27.097, 0.83, (1.801, 34.97)),  # 1
        (17.249, 3.0, (1.497, 81.54)),
        (111.151, 0.15, None),
        (19.58, 2.23, (1.497, 81.54)),
        (100.64, d5, None),  # 5
        (-347.813, 0.4, (1.883, 40.76)),
        (5.878, 2.34, None),
        (-24.308, 0.4, (1.72916, 54.68)),
        (17.062, 0.2, None),
        (10.971, 1.13, (1.94595, 17.98)),  # 10
        (40.238, d11, None),
        (INF, 0.66, None),  # 12: stop
        (6.146, 2.96, (1.58313, 59.38)),
        (-18.801, 0.74, None),
        (20.683, 0.4, (1.90366, 31.31)),  # 15
        (4.568, 2.72, (1.51633, 64.14)),
        (-7.182, d17, None),
        (-5.206, 0.4, (1.51633, 64.14)),
        (9.484, d19, None),
        (144.745, 2.16, (1.53071, 55.6)),  # 20
        (-6.167, d21, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8416505B2/example-2")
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
