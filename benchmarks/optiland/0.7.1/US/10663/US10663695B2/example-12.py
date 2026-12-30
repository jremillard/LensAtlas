"""Miniature camera lens, 5 elements, 3.47 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 0.00886328, -0.1410589, 0.5800478, -1.281237, 1.395876, -0.6265311, 0.0),
    3: (0.0, -0.2704228, 0.2542842, 0.7555125, -2.506911, 2.466285, -0.8611065, 0.0),
    4: (0.0, -0.2474858, 0.2855587, 0.5367667, -1.616293, 1.23933, -0.1685844, 0.0),
    5: (0.0, -0.06197325, 0.4321159, -1.892535, 6.925819, -11.65431, 7.696204, 0.0),
    6: (0.0, -0.1698988, 0.009625543, -0.4083891, 0.4810476, -0.01954338, -0.1241528, 0.0),
    7: (0.0, -0.09159046, 0.1353374, -1.205936, 3.022889, -4.806486, 4.232884, -1.429458),
    8: (0.0, 0.02198821, 0.6632746, -1.243639, 0.8065024, -0.1890639, 0.04038676, -0.01973331),
    9: (-3.0, 0.1159443, -0.1255641, 0.2494593, -0.1763941, 0.01121539, 0.02839229, -0.007525058),
    10: (0.0, 0.2907981, -0.7384701, 0.7088927, -0.483972, 0.2408469, -0.06863161, 0.007925794),
    11: (0.0, 0.2071839, -0.471764, 0.3801695, -0.1881558, 0.06286589, -0.01237241, 0.001032907),
    12: (0.0, -0.2981961, 0.1672173, -0.018847, -0.01204049, 0.004949415, -0.0007391617, 4.119562e-05),
    13: (-11.0, -0.1577371, 0.08470233, -0.02783221, 0.004587396, -0.0002356925, -4.023743e-05, 5.59562e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.4116, None),  # 1
    (1.1656, 0.67, 1.439),
    (3.2584, 0.0323, None),
    (2.4999, 0.22, 1.65),
    (2.284, 0.3256, None),  # 5
    (7.1913, 0.3076, 1.535),
    (13.3005, 0.2437, None),
    (-2.0572, 0.3377, 1.535),
    (-1.1708, 0.02, None),
    (INF, 0.275, 1.65),  # 10
    (INF, 0.1618, None),
    (52.8885, 0.45, 1.535),
    (1.4558, 0.1508, None),
    (INF, 0.21, 1.517),
    (INF, 0.601, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10663695B2/example-12")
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
