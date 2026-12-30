"""Small fast projection lens f/1.1, 4.6 mm, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.2342, -0.001234, -0.0006121, 7.252e-05, -5.481e-06, -1.399e-06, 0.0),
    2: (-4.997, 0.00352, -0.0006229, 0.0001151, 2.206e-06, -1.86e-08, 0.0),
    3: (-0.1117, -0.01102, 0.01854, -0.001102, -2.235e-05, 1.105e-05, 0.0),
    4: (-4.539, -0.06495, 0.02393, -0.0007746, -0.0007474, 0.0001484, -1.317e-06),
    5: (1.011, -0.008386, 0.001855, -0.0002023, -8.22e-05, 1.37e-05, -5.206e-07),
    6: (0.2797, -0.03215, 0.00915, -0.001743, 0.0001299, -1.892e-06, -1.286e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.742, 1.304, 1.545),  # 1
    (21.483, 1.598, None),
    (-1.965, 0.658, 1.636),
    (-1.843, 0.058, None),
    (5.67, 1.765, 1.636),  # 5
    (5.217, 0.553, None),
    (INF, 0.7, 1.516),
    (INF, 0.2, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12585095B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
