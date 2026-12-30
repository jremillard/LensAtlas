"""Miniature camera lens, 4 elements, 2.68 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2824, 0.0074569, -0.095613, 1.2423, -5.8623, 12.847, -13.603, 5.4441),
    2: (39.7829, -0.055338, 0.024126, -1.6594, 9.0961, -25.489, 34.167, -18.281),
    4: (91.5601, -0.14774, -0.72162, 1.6565, -5.4087, 14.357, -26.295, 20.055),
    5: (-83.1198, -0.027785, -0.21709, -2.0157, 8.9262, -17.485, 16.568, -5.8516),
    6: (-0.846, 0.72333, -2.0252, 3.3328, -3.9654, 5.61, -5.1002, 1.7628),
    7: (-2.7534, -0.13423, -0.90526, 4.0062, -9.5217, 12.65, -8.2701, 2.0948),
    8: (-1.3874, -0.46097, 0.46392, -0.38274, 0.2216, -0.081453, 0.016599, -0.0013968),
    9: (-5.9267, -0.10023, 0.021762, 0.011125, -0.017621, 0.0089432, -0.0022004, 0.00021301),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.47, 0.4422, 1.53),  # 1
    (5.1876, 0.0758, None),
    (INF, 0.4468, None),
    (-8.1499, 0.235, 1.53),
    (-7.1057, 0.2155, None),  # 5
    (-0.8017, 0.4194, 1.62),
    (-0.754, 0.035, None),
    (1.1245, 0.3928, 1.62),
    (0.8779, 0.611, None),
    (INF, 0.61, 1.52),  # 10
    (INF, 0.4476, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112589B2/table-4")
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
