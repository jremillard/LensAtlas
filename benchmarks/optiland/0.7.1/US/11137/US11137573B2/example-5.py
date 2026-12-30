"""Dot projector lens, 3 lenses, 3.54 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-14.0655, 0.040492, -0.06245, 0.38444, -0.24728, 0.23434),
    2: (0.6552, -0.18559, 0.31456, -0.10484, -0.05276, 0.43063),
    3: (-0.3305, 0.14242, 1.9738, -7.7372, 14.805, -16.9),
    4: (1.7314, 0.71021, 1.3595, -4.3531, 13.515, -19.659),
    5: (10.4945, -0.05376, 0.005637, -0.00853, -0.01852, 0.032693),
    6: (-0.0747, 0.001914, 0.000816, -0.0009, 0.000918, -0.00312),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.1973, 0.5327, 1.68),  # 1
    (-1.5553, 0.5059, None),
    (-0.7541, 0.3, 1.55),
    (1.3646, 0.7639, None),
    (-4.5098, 0.6936, 1.57),  # 5
    (-0.9765, 0.05, None),
    (INF, 1000.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11137573B2/example-5")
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
