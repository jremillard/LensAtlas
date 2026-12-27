"""US8928993B2/example-3: zoom lens, 10 elements, 5.05 to 19.49 mm, f/1.85 to 2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d17, d19
    1: (5.05, 1.85, 0.3, 19.58, 3.33, 3.82),
    2: (9.5, 2.22, 4.91, 7.86, 5.35, 5.31),
    3: (19.49, 2.82, 14.26, 1.15, 9.82, 6.97),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.376e-04, -2.97778e-06, -3.44388e-08),
    11: (0.0, 7.33111e-05, -2.67414e-06, 0.0),
    17: (0.0, 8.08396e-05, 8.15239e-07, 0.0),
    18: (0.0, -9.67408e-05, -7.54455e-07, 2.45503e-08),
}  # fmt: skip


def rows(d2, d8, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (45.61, 1.98, (1.437, 95.1)),  # 1
        (-62.539, d2, None),
        (-177.607, 0.4, (1.883, 40.76)),
        (8.662, 3.16, None),
        (-30.819, 0.4, (1.72916, 54.68)),  # 5
        (106.371, 0.19, None),
        (18.181, 1.57, (1.92286, 18.9)),
        (107.134, d8, None),
        (INF, 0.1, None),  # 9: stop
        (8.164, 1.8, (1.7432, 49.29)),  # 10
        (2266.058, 0.1, None),
        (7.396, 1.74, (1.883, 40.76)),
        (52.632, 0.4, (1.84666, 23.78)),
        (4.647, 1.7, None),
        (-19.473, 0.4, (1.60342, 38.03)),  # 15
        (20.125, 1.15, (1.7432, 49.29)),
        (-17.07, d17, None),
        (10.632, 1.38, (1.52542, 55.78)),
        (38.861, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8928993B2/example-3")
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
