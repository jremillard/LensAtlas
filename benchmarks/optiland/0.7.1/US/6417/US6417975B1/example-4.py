"""Camera lens, 6 elements, 4.45 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0029609, -0.00018008, 5.9843e-06, -8.1068e-08),
    2: (0.0, 0.0024791, -0.00072633, -3.8558e-06, 0.0),
    6: (0.0, 0.00079719, 2.5473e-05, 1.9582e-05, 0.0),
    7: (0.0, 0.0041192, 0.00014598, 1.5095e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-25.047, 1.835, 1.5251),  # 1
    (3.236, 5.109, None),
    (8.334, 1.991, 1.7725),
    (-18.189, 2.129, None),
    (INF, 1.506, None),  # 5
    (-74.71, 1.774, 1.5251),
    (-6.086, 0.727, None),
    (-8.96, 0.75, 1.7985),
    (8.054, 3.876, 1.7725),
    (-6.465, 1.198, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 2.205377, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417975B1/example-4")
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
