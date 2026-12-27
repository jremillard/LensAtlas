"""US8416505B2/example-6: zoom lens, 11 elements, 4.55 to 140 mm, f/2.78 to 7. Optiland 0.7.1.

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
    1: (4.55, 2.78, 0.4, 23.46, 5.62, 1.54, 2.68, 0.49),
    2: (23.0, 4.6, 17.55, 8.41, 9.45, 6.61, 1.77, 0.53),
    3: (140.0, 7.0, 32.05, 0.9, 8.8, 15.93, 0.8, 0.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -1.36479e-04, 3.73634e-06, -6.40571e-09),
    9: (0.0, -1.0855e-04, 5.62375e-06, 0.0),
    13: (0.0, -1.88539e-04, 1.11154e-06, 0.0),
    14: (0.0, 3.56276e-04, 1.24325e-06, 0.0),
    21: (0.0, 1.05e-03, -1.78207e-05, 2.43867e-07),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (45.206, 1.0, (1.883, 40.76)),  # 1
        (25.345, 4.07, (1.437, 95.1)),
        (-485.8, 0.15, None),
        (24.539, 3.33, (1.497, 81.54)),
        (230.426, d5, None),  # 5
        (250.0, 0.4, (1.883, 40.76)),
        (7.782, 3.56, None),
        (-11.908, 0.45, (1.6779, 54.89)),
        (23.948, 0.25, None),
        (17.898, 1.77, (1.94595, 17.98)),  # 10
        (-361.806, d11, None),
        (INF, 0.3, None),  # 12: stop
        (7.323, 2.12, (1.55332, 71.68)),
        (-32.96, 1.27, None),
        (28.799, 0.92, (1.90366, 31.32)),  # 15
        (5.744, 2.57, (1.51742, 52.43)),
        (-11.326, d17, None),
        (-33.381, 0.4, (1.59201, 67.02)),
        (6.761, d19, None),
        (54.355, 2.73, (1.58913, 61.15)),  # 20
        (-7.762, d21, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8416505B2/example-6")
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
