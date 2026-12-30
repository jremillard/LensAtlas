"""Miniature camera lens, 5 elements, 3.73 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it
DISTANCE = 350.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.39206, -0.02109, 0.136323, -0.37381, 0.236975, 1.496053, -5.75625, 9.948582, -8.64525, 3.023064),
    3: (-81.0571, -0.14217, 0.149877, 0.033171, -0.91181, -0.08491, 4.208622, 2.144105, -13.1916, 8.541888),
    4: (0.0, -0.1359, 0.481958, -1.04684, 0.410585, 1.376978, 0.66312, -2.21877, 0.020723, 0.768906),
    5: (6.204578, -0.0273, 0.20896, -0.41393, 0.709261, -1.25275, 0.233429, 5.370508, -9.89845, 5.707015),
    6: (0.690906, -0.17739, 0.080799, 0.2349, -1.40717, 2.853683, -1.88136, -2.19131, 4.210459, -1.95797),
    7: (0.0, -0.16342, 0.133151, -0.18726, 0.1456, -0.06085, 0.096963, -0.15236, 0.100958, -0.02411),
    8: (-6.35652, -0.11724, 0.100143, -0.07307, 0.007872, -0.00965, 0.01347, 0.008068, -0.0088, 0.001694),
    9: (-0.55694, 0.055402, 0.030638, 0.002734, -0.00167, 2.43e-05, -0.0004, -6.1e-05, 0.000125, -2.1e-05),
    10: (-0.74975, 0.086011, -0.00566, 0.000209, 6.94e-05, -8.5e-06, -9.3e-07, 4.59e-07, -4.5e-08, 1.76e-09),
    11: (2.47542, -0.05458, 0.013861, -0.00328, 0.000357, -4.9e-06, -2.5e-06, -3.1e-07, 1.43e-07, -1e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.04, None),  # 1
    (1.610065, 0.86016, 1.54),
    (8.377256, 0.030181, None),
    (10.27445, 0.216748, 1.67),
    (3.926787, 0.256596, None),  # 5
    (3.699464, 0.317756, 1.64),
    (4.177242, 0.380121, None),
    (-7.83723, 0.752174, 1.54),
    (-1.25456, 0.505479, None),
    (-1.35843, 0.370323, 1.53),  # 10
    (5.572868, 0.3, None),
    (INF, 0.21, 1.51),
    (INF, 0.338933, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11966028B2/table-1")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
