"""US8804249B2/example-12: zoom lens, 8 elements, 5.06 to 19.43 mm, f/2.05 to 2.97. Optiland 0.7.1.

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
    1: (5.06, 2.05, 0.3, 18.32, 6.25, 3.1),
    2: (9.82, 2.43, 5.2, 7.29, 7.2, 5.69),
    3: (19.43, 2.97, 12.92, 1.45, 10.16, 8.34),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.03812e-04, 3.89448e-07, -5.60558e-09),
    11: (0.0, 4.54452e-05, 1.5124e-06, 0.0),
    15: (0.0, -2.0261e-04, -4.57528e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (27.257, 2.06, (1.497, 81.54)),  # 1
        (-143.042, d2, None),
        (218.088, 0.7, (1.883, 40.76)),
        (7.353, 3.45, None),
        (-20.32, 0.6, (1.883, 40.76)),  # 5
        (171.432, 0.2, None),
        (21.069, 1.5, (1.92286, 18.9)),
        (-109.751, d8, None),
        (INF, 0.1, None),  # 9: stop
        (8.911, 1.69, (1.58313, 59.38)),  # 10
        (-30.393, 0.1, None),
        (7.41, 2.45, (1.883, 40.76)),
        (86.809, 0.45, (1.8081, 22.76)),
        (4.576, d14, None),
        (8.914, 1.8, (1.52542, 55.78)),  # 15
        (70.0, d16, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-12")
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
