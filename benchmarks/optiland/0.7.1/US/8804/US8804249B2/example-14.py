"""US8804249B2/example-14: zoom lens, 8 elements, 5.06 to 24.29 mm, f/2.01 to 3.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16
    1: (5.06, 2.01, 0.3, 18.53, 6.16, 2.8),
    2: (11.08, 2.48, 5.96, 6.55, 6.99, 6.12),
    3: (24.29, 3.13, 14.87, 1.45, 12.25, 7.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.40623e-04, -1.06642e-06, -4.5367e-08),
    11: (0.0, 9.85056e-05, 1.32195e-06, 0.0),
    15: (0.0, -1.04711e-04, 1.04972e-06, 0.0),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (20.051, 2.02, (1.497, 81.54)),  # 1
        (187.279, d2, None),
        (60.222, 0.7, (1.883, 40.76)),
        (6.923, 3.26, None),
        (-21.75, 0.6, (1.883, 40.76)),  # 5
        (96.915, 0.2, None),
        (17.396, 1.39, (1.92286, 18.9)),
        (211.623, d8, None),
        (INF, 0.1, None),  # 9: stop
        (7.347, 1.99, (1.58313, 59.38)),  # 10
        (-26.375, 0.1, None),
        (7.95, 2.12, (1.91082, 35.25)),
        (1794.936, 0.45, (1.8081, 22.76)),
        (4.35, d14, None),
        (9.728, 1.8, (1.52542, 55.78)),  # 15
        (70.0, d16, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-14")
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
