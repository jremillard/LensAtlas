"""Camera lens, 7 elements, 4.0183 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.1808, -0.0069706, 0.00043652, -1.632e-05, 3.4132e-07, -3.1525e-09, 3.0514e-12),
    2: (-0.652, -0.01291, 0.00051764, -3.7246e-06, -2.5544e-06, 2.7265e-09, 2.4055e-09),
    8: (-99.0, -0.0016697, 0.00012784, -1.893e-05, 8.4212e-07, -3.7826e-09, -5.1172e-10),
    9: (2.2552, -0.0017364, 0.00017735, -1.6706e-05, 3.6523e-07, -7.035e-09, 1.4336e-10),
    13: (-1.2, -0.0017521, -7.697e-06, -3.0484e-06, -1.701e-07, 1.682e-09, -1.4363e-10),
    14: (0.2328, -0.0019796, 1.3886e-05, -8.1978e-06, 1.257e-07, 1.8044e-09, -2.5365e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.3796, 1.2, 1.59),  # 1
    (1.8553, 3.2873, None),
    (-6.9178, 3.6344, 1.69),
    (-9.6411, 1.3351, None),
    (INF, 0.1, None),  # 5
    (5.3474, 1.9765, 1.62),
    (-17.2394, 0.8093, None),
    (120.0, 1.0, 1.59),
    (6.8901, 0.1, None),
    (5.8237, 3.2696, 1.5),  # 10
    (-3.4047, 1.0, 1.85),
    (-8.9146, 0.7064, None),
    (5.3848, 1.4554, 1.59),
    (8.0591, 0.4069, None),
    (INF, 1.05, 1.52),  # 15
    (INF, 2.6734, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12360344B2/table-18")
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
