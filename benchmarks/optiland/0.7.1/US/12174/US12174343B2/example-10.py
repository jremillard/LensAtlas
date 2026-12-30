"""Wide-angle lens, 2 elements, 0.87 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (16.005, 1.3252, -1.4936, -0.21568, -2.5552, -1.6221e-06, -1.4352e-06),
    2: (0.0575, 3.3222, 29.882, -207.62, 1258.5, 4.9403e-08, -4.1702e-10),
    4: (-90.0, -3.422, 29.371, -1175.5, 5191.7, -2.0131e-07, 4.3571e-08),
    5: (0.434, 0.52549, -7.1656, 105.51, -668.8, 2.5494e-08, -8.0269e-10),
    6: (0.0, -0.55175, -1.8052, -9.1508, 4.0814, -2.3728e-05, 8.3786e-09),
    7: (0.0, 0.53875, -3.3879, 3.8628, -2.2918, -8.0836e-06, 3.7892e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.9021, 0.23, 1.54556),  # 1
    (0.6455, 0.37, None),
    (INF, 0.014, None),
    (6.40245, 0.335, 1.545),
    (-0.4316, 0.308, None),  # 5
    (INF, 0.306, 1.63),
    (INF, 0.033, None),
    (INF, 0.21, 1.517),
    (INF, 0.5001, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12174343B2/example-10")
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
