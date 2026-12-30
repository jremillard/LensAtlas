"""Camera lens, 5 elements, 5.17 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0049248, -0.00022014, 4.0538e-06, 0.0, 0.0),
    4: (0.0, 0.0070371, 0.00045354, -3.2645e-05, 0.0, 0.0),
    9: (0.0, 0.00068906, 9.9755e-05, -9.028e-06, 5.5126e-07, 0.0),
    10: (0.0, 0.0031522, -5.4614e-05, 5.2142e-05, -7.6446e-06, 4.5022e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.531, 2.678, 1.84666),  # 1
    (6.173, 0.121, None),
    (7.73, 1.0, 1.5251),
    (2.587, 4.829, None),
    (INF, 1.013, None),  # 5
    (-89.469, 0.75, 1.7985),
    (6.019, 3.302, 1.7725),
    (-6.659, 1.017, None),
    (5.852, 2.872, 1.5251),
    (250.706, 1.017, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 2.000472, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-3")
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
