"""US9285570B2/example-8: zoom lens, 8 elements, 5.02 to 19.28 mm, f/2.03 to 3.04. Optiland 0.7.1.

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
    1: (5.02, 2.03, 0.3, 18.6, 5.59, 3.39),
    2: (9.74, 2.44, 5.3, 7.84, 6.85, 5.68),
    3: (19.28, 3.04, 11.83, 1.44, 9.36, 9.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.37324e-04, 3.49675e-07, -2.71205e-07),
    11: (0.0, 8.31355e-05, 1.91057e-06, -1.87205e-07),
    15: (0.0, -1.64352e-04, 1.02631e-06, 1.53888e-08),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (32.414, 2.0, (1.497, 81.54)),  # 1
        (-97.605, d2, None),
        (313.814, 0.4, (1.883, 40.76)),
        (7.277, 3.1, None),
        (-23.619, 0.4, (1.883, 40.76)),  # 5
        (2994.422, 0.2, None),
        (17.053, 1.45, (1.92286, 18.9)),
        (130.798, d8, None),
        (INF, 0.1, None),  # 9: stop
        (7.22, 1.94, (1.58313, 59.38)),  # 10
        (-28.414, 0.5, None),
        (7.159, 1.7, (1.883, 40.76)),
        (24.199, 0.4, (1.8081, 22.76)),
        (4.288, d14, None),
        (10.186, 1.6, (1.52542, 55.78)),  # 15
        (90.0, d16, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9285570B2/example-8")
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
