"""Miniature camera lens, 5 elements, 3.852 mm, f/2.082. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.85014

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.66293, 0.033903, 0.012522, 0.01573, -0.044853, -0.0023437, 0.058639, -0.085119),
    3: (55.824, -0.16738, 0.22277, -0.17236, -0.049006, -0.031577, -0.0057653, 0.053998),
    4: (222.65, -0.04553, 0.31551, -0.26168, 0.081013, 0.056053, -0.23455, 0.24544),
    5: (33.32, 0.059417, 0.23744, -0.23693, -0.0028761, 0.24066, 0.54944, -0.72845),
    6: (2218.7, -0.24729, -0.038346, 0.15786, -0.71382, 0.29645, 1.6937, -1.7377),
    7: (-99.036, -0.19199, -0.015861, 0.02836, -0.081837, -0.045798, 0.33119, -0.19797),
    8: (2.7812, 0.00015501, -0.008644, 0.02709, -0.044997, 0.026509, -0.0031012, -0.00098139),
    9: (-3.4314, -0.056609, 0.022957, 0.021039, -0.014481, 0.0023835, 0.000419, -0.00013913),
    10: (-26.734, -0.11784, 0.048176, -0.0087605, 0.00076445, -2.5497e-06, -3.4883e-06, -1.3589e-08),
    11: (-10.966, -0.074109, 0.026353, -0.0070089, 0.00095824, -2.9656e-05, -8.5861e-06, 7.8918e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.339, 0.267, 1.5441),  # 1
    (INF, 0.349, 1.5441),  # 2: stop
    (7.497, 0.043, None),
    (-20.263, 0.224, 1.651),
    (6.025, 0.339, None),  # 5
    (-38.494, 0.193, 1.689),
    (397.495, 0.439, None),
    (-4.509, 0.721, 1.5441),
    (-1.051, 0.318, None),
    (-3.742, 0.396, 1.5352),  # 10
    (1.507, 0.341, None),
    (INF, 0.21, 1.5168),
    (INF, 0.594, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9915809B1/embodiment-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=39.985)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
