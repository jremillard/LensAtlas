"""Projection lens with an image inside, 17 elements, 1 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-13.5428976, 0.0105602474, 0.000955579651, -0.000643015389, 0.000113109956, -3.81445147e-06, -2.38351866e-06, 3.94327461e-07, 1.24079221e-08, -7.66002252e-09, 2.73119271e-10, 6.44673173e-11, -4.20770176e-12, -2.08850073e-13, 1.75846736e-14),
    2: (-16.0, 0.0304503443, -0.0350906663, 0.0443153844, -0.0371259683, 0.0212951279, -0.00867078005, 0.00256052257, -0.000554620706, 8.81650304e-05, -1.01650935e-05, 8.26667339e-07, -4.49279807e-08, 1.4635236e-09, -2.15981067e-11),
    9: (0.0, 0.0, -0.0209021875, 0.0, 0.000365640647, 0.0, 0.000390485521, 0.0, -3.64051472e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -0.0187380139, 0.0, 0.000236757605, 0.0, 0.000506488383, 0.0, -6.36910953e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-16.0, -0.0352510142, 0.0765700909, -0.0631865404, -0.00231274643, 0.0410452869, -0.0207417323, -0.00615424948, 0.00788178459, -0.0010434645, -0.000966846622, 0.000328020248, 1.81934662e-05, -2.13183148e-05, 2.51851322e-06),
    20: (-3.55145419, -0.0414012658, 0.0940935863, -0.0744058991, 0.0119536391, 0.0259993151, -0.0161586348, -0.000753793923, 0.00320069179, -0.00058391509, -0.000232214096, 8.04705642e-05, 7.45405338e-07, -2.35948314e-06, 1.67477386e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.0172, 0.6705, 1.53158),  # 1
    (686.8633, 1.8474, None),
    (13.1134, 0.4124, 1.58913),
    (4.0678, 0.7622, None),
    (6.4589, 0.2849, 1.8919),  # 5
    (3.2021, 0.747, None),
    (6.2815, 0.2319, 1.71299),
    (2.6602, 1.0792, None),
    (3.621, 0.4134, 1.58573),
    (3.3516, 1.3409, None),  # 10
    (INF, 3.4865, 1.56883),
    (INF, 0.2682, None),
    (6.3502, 1.8775, 1.7725),
    (-5.2028, 0.2682, 1.7552),
    (-12.2145, 1.9707, None),  # 15
    (6.2471, 1.8785, 1.497),
    (-3.249, 0.2252, 1.84666),
    (-8.7987, 2.9636, None),
    (-4.4943, 0.5464, 1.6935),
    (-2.6819, 8.7512, None),  # 20
    (-20.0883, 1.5047, 1.7725),
    (-8.3163, 14.0409, None),
    (77.382, 0.945, 1.8061),
    (-27.3492, 13.6714, None),
    (3.5893, 0.4631, 1.51742),  # 25
    (4.3937, 5.5025, None),
    (-3.3121, 0.2084, 1.85478),
    (15.2642, 0.0259, None),
    (17.7844, 1.0871, 1.497),
    (-4.6622, 0.0041, None),  # 30
    (23.3221, 1.072, 1.497),
    (-6.4843, 4.2135, None),
    (20.8547, 0.9882, 1.89286),
    (-22.7102, 3.0842, None),
    (INF, 11.8003, 1.51633),  # 35
    (INF, 0.0, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10871638B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
