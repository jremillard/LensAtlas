"""US8643764B2/table-13: zoom lens, 10 elements, 6.05 to 23.45 mm, f/1.85 to 3.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d17, d19, d21
    1: (6.05, 1.85, 30.78, 4.5, 3.95, 2.65),
    2: (11.88, 2.32, 9.72, 10.25, 5.6, 2.65),
    3: (23.45, 3.65, 2.0, 28.52, 3.53, 2.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.898, 4.94412e-05, 5.12783e-08, -3.52831e-09, -2.6388e-12),
    8: (-0.869, 1.24216e-05, 1.18371e-06, 0.0, 0.0),
    9: (0.0, 4.55665e-05, 1.32355e-06, 0.0, 0.0),
    15: (0.0, 2.41865e-05, -8.36542e-07, 0.0, 0.0),
    20: (0.0, -1.81199e-04, 2.47633e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (24.308, 1.3, (1.58313, 59.38)),  # 1
        (12.456, 4.68, None),
        (-73.175, 1.2, (1.816, 46.62)),
        (12.817, 2.87, None),
        (19.872, 2.63, (2.00069, 25.46)),  # 5
        (70.108, d6, None),
        (INF, 0.34, None),  # 7: stop
        (15.669, 1.99, (1.7432, 49.34)),
        (336.46, 0.1, None),
        (8.306, 2.54, (1.734, 51.47)),  # 10
        (16.309, 0.8, (1.76182, 26.52)),
        (6.314, 2.02, None),
        (-100.0, 0.7, (1.69895, 30.13)),
        (19.39, 2.5, (1.51633, 64.14)),
        (-14.108, 0.32, None),  # 15
        (INF, 0.1, (1.59, 30)),
        (INF, d17, None),
        (18.851, 2.7, (1.48749, 70.23)),
        (-36.406, d19, None),
        (-38.875, 1.0, (1.58313, 59.38)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8643764B2/table-13")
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
