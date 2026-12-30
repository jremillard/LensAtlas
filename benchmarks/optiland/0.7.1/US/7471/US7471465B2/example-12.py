"""Small fisheye lens, 5 elements, 0.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.006e-05, -9.094e-07, -1.45e-08, 4.52e-10),
    4: (0.0909, 0.00287, -7.51e-06, 7.866e-06, -7.428e-07),
    5: (0.0, -0.0006668, 1.684e-05, 1.689e-06, -7.958e-08),
    6: (-2.1245, 0.001453, 0.0005065, -6.029e-06, -6.009e-06),
    9: (1.1573, -0.179, -0.1381, -0.07804, 0.0),
    10: (-0.8995, 0.04363, 0.009781, 0.001891, 0.01721),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.273, 1.2, 1.6031),  # 1
    (8.789, 3.76, None),
    (37.036, 0.95, 1.5251),
    (6.341, 2.793, None),
    (-11.579, 0.907, 1.5251),  # 5
    (1.676, 1.08, None),
    (3.929, 7.0, 1.8467),
    (2.62, 0.1, None),
    (1.217, 2.426, 1.5163),
    (-1.343, 0.847, None),  # 10
    (INF, 0.5, 1.5163),
    (INF, 1.03, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-12")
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
