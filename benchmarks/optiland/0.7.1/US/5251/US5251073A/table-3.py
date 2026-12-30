"""Wide-angle lens, 6 elements, 1.846 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000310441, -1.79084e-06, 7.10398e-09),
    8: (0.0, -0.00168858, 2.44339e-05, -6.39913e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (226.231, 2.6, 1.7847),  # 1
    (43.6, 1.2, 1.8032),
    (3.49, 5.48, None),
    (INF, 3.13, None),
    (8.766, 5.63, 1.8042),  # 5
    (-4.097, 1.15, 1.9176),
    (27.65, 0.08, None),
    (11.004, 3.29, 1.7433),
    (-8.212, 0.03, None),
    (10.765, 3.32, 1.7292),  # 10
    (-25.66, 3.236957, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251073A/table-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
