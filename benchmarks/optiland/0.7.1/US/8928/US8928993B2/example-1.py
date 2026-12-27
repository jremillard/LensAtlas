"""US8928993B2/example-1: zoom lens, 8 elements, 5.06 to 19.43 mm, f/2.04 to 3.06. Optiland 0.7.1.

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
    1: (5.06, 2.04, 0.3, 18.49, 6.09, 3.23),
    2: (9.82, 2.46, 5.3, 7.68, 7.23, 5.63),
    3: (19.43, 3.06, 12.29, 1.44, 9.66, 8.97),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.56614e-04, -2.66751e-07, -2.38109e-07),
    11: (0.0, 1.04332e-04, 1.85779e-06, -1.38006e-07),
    15: (0.0, -1.67784e-04, 7.36083e-07, 2.38133e-08),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (32.135, 2.0, (1.497, 81.54)),  # 1
        (-102.316, d2, None),
        (328.385, 0.4, (1.883, 40.76)),
        (7.29, 3.1, None),
        (-22.607, 0.4, (1.883, 40.76)),  # 5
        (833.87, 0.2, None),
        (17.699, 1.45, (1.92286, 18.9)),
        (307.224, d8, None),
        (INF, 0.1, None),  # 9: stop
        (6.919, 1.99, (1.58313, 59.38)),  # 10
        (-28.825, 0.1, None),
        (7.122, 1.7, (1.883, 40.76)),
        (21.541, 0.4, (1.8081, 22.76)),
        (4.206, d14, None),
        (10.426, 1.6, (1.52542, 55.78)),  # 15
        (90.0, d16, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8928993B2/example-1")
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
