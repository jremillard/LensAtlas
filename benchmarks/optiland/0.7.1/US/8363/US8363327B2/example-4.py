"""Projection lens, 5 elements, 9.979 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.74354, 0.0004497, 5.9283e-05, -1.0369e-05, 9.9968e-07, -4.6539e-08),
    2: (-2.00361, 0.0016677, -7.3787e-05, 6.9476e-06, -5.1297e-07, 2.8092e-08),
    6: (-0.58068, 0.00034004, -1.3671e-05, 3.1281e-06, 2.7801e-07, -4.7868e-09),
    7: (-19.9984, 0.0008013, 6.4856e-05, -1.5541e-05, 2.5029e-06, -1.186e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.65806, 2.622283, 1.525279),  # 1
    (-5.08597, 0.1, None),
    (INF, 0.1, None),
    (10.95166, 1.705105, 1.697426),
    (-16.0621, 0.1, None),  # 5
    (4.002811, 1.594382, 1.525279),
    (9.583605, 0.223399, None),
    (15.72755, 1.006873, 1.845613),
    (4.192296, 7.301892, None),
    (7.563638, 3.156196, 1.563285),  # 10
    (99.50797, 0.380879, None),
    (INF, 0.4, 1.506903),
    (INF, 0.306, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8363327B2/example-4")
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
