"""Telephoto lens, 3 elements, 27.5 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (79.9829, 0.002232, 0.0005851, -0.00018398, 3.0833e-05, -3.5575e-06, 2.6401e-07, -1.1763e-08, 2.8675e-10, -2.9497e-12),
    2: (87.6556, 0.0029556, 0.00064668, -0.00019549, 3.3455e-05, -3.9939e-06, 3.0985e-07, -1.4626e-08, 3.8627e-10, -4.4442e-12),
    6: (-1.1705, 0.0047735, 0.00013814, -0.00011915, 1.9149e-05, -1.7254e-06, 9.2408e-08, -2.7768e-09, 4.1044e-11, -2.0168e-13),
    7: (-4.3213, -0.0030512, 0.0010173, -0.00020903, 2.6911e-05, -2.2766e-06, 1.2405e-07, -4.1265e-09, 7.5882e-11, -5.852e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-38.6435, 0.3, 1.546),  # 1
    (-43.4856, 1.7757, None),
    (INF, 0.7804, None),
    (-12.5242, 1.3734, 1.642),
    (-5.9793, 0.7705, None),  # 5
    (-3.2305, 0.3, 1.666),
    (-3.7364, 6.8432, None),
    (INF, 0.21, 1.517),
    (INF, 21.364272, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11579407B2/table-13")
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
