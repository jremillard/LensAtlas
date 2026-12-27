"""US8953252B2/example-10: zoom lens, 8 elements, 4.35 to 22.64 mm, f/3.35 to 6.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d15, d17
    1: (4.35, 3.35, 0.2, 10.14, 3.15, 4.27),
    2: (12.8, 5.47, 5.39, 4.31, 12.56, 3.3),
    3: (41.75, 6.58, 14.48, 0.2, 17.03, 3.3),
    4: (7.23, 4.52, 0.68, 6.53, 8.71, 3.3),
    5: (22.64, 6.73, 9.04, 2.39, 17.62, 3.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.90378e-05, -1.82067e-08, 3.61899e-10, 0.0),
    7: (0.0, 4.29995e-04, 7.48907e-06, -2.97045e-07, 6.27937e-08),
    10: (0.0, -2.67417e-04, -1.50495e-05, -2.18746e-07, 0.0),
    12: (0.0, -1.16806e-03, -1.40856e-04, 1.17499e-05, -1.39266e-06),
    13: (0.0, 8.6895e-04, -6.6482e-05, 1.13168e-05, 0.0),
    15: (0.0, 3.48056e-03, 4.51107e-04, -1.4451e-05, 1.00163e-05),
    17: (0.0, 3.607e-04, -2.4088e-05, 7.462e-07, -1.023e-08),
}  # fmt: skip


def rows(d4, d10, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (19.807, 0.7, (1.63493, 23.9)),  # 1
        (12.136, 0.1, None),
        (11.271, 3.09, (1.53071, 55.69)),
        (-54.902, d4, None),
        (-55.233, 0.31, (1.883, 40.76)),  # 5
        (4.839, 1.79, None),
        (-66.497, 0.6, (1.53071, 55.69)),
        (5.281, 0.1, None),
        (5.539, 1.94, (1.63493, 23.9)),
        (-481687.59, d10, None),  # 10
        (INF, 0.2, None),  # 11: stop
        (3.622, 2.12, (1.497, 81.54)),
        (-13.066, 0.6, None),
        (16.552, 0.96, (1.63493, 23.9)),
        (4.7, d15, None),  # 15
        (INF, 1.7, (1.53071, 55.69)),
        (-10.508, d17, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.5168, 64.2)),  # 20
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8953252B2/example-10")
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
