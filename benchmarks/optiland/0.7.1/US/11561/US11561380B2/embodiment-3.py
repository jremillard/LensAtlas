"""Fisheye lens for a camera, 0.945 mm, f/2.04, 213 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0, 7.72251e-06, 0.0, 0.0, 0.0),
    4: (-1.50814, 0.0088401, 0.0400497, -0.0216892, -0.00536846, 0.00582333),
    5: (0.0, -0.0350614, 0.0156806, -0.0275038, 0.0145123, 0.000329581),
    6: (0.0, 0.0188613, 0.0176225, -0.0211391, -0.00226131, 0.0112143),
    10: (0.0, 0.0699611, -0.113182, 0.105786, -0.0636463, 0.0195813),
    11: (0.0732395, 0.6053, -0.802068, 0.506018, -0.154055, 0.0116737),
    12: (-1.2712, 0.033229, -0.0277814, 0.035079, -0.016737, 0.00388748),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.875, 1.743, 1.876),  # 1
    (2.752, 1.773, None),
    (-23.346, 0.6, 1.546),
    (1.542, 1.033, None),
    (-12.117, 1.412, 1.641),  # 5
    (-2.01, 0.248, None),
    (INF, 0.129, None),
    (6.667, 1.24, 1.7),
    (-2.411, 0.104, None),
    (-4.19, 0.5, 1.641),  # 10
    (1.458, 1.912, 1.546),
    (-1.894, 0.05, None),
    (INF, 0.88, None),
    (INF, 0.7, 1.5168),
    (INF, 0.07, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11561380B2/embodiment-3")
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
out["fL1"] = None  # this program cannot calculate it
out["fL12"] = None  # this program cannot calculate it
out["fL56"] = None  # this program cannot calculate it
out["fR"] = None  # this program cannot calculate it
print(json.dumps(out))
