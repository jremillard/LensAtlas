"""Zoom lens, 18 elements, 1 to 11.4 mm, f/1.96 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d15, d25, d30, d35
    1: (0.167, 6.572, 1.633, 0.167, 0.712),
    2: (4.425, 2.313, 0.952, 0.849, 0.711065),
    3: (6.236, 0.502, 1.415, 0.386, 0.711036),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    20: (17267.14595, -0.0004061735325, -0.009214105706, -0.004506581303, 0.001582739968, 0.00189595942, -0.001372069322, -0.001069468808, -0.001044528509, -0.002628451665, 0.002279315901, 0.00730796194, -0.001324720969, -0.004478487558, -0.001511264196, -0.002049640394, 0.0009345751027, 0.006352979467, -0.003537264569),
    29: (-0.6156172422, 1.965877545e-05, -0.003099321775, -0.0002149345357, 0.0001628919914, 5.316147538e-05, -2.444344034e-05, -2.642774403e-05, -1.019262688e-05, 3.832513267e-07, 6.028876096e-06, 1.257447078e-06, -2.977452708e-07, -3.363492773e-06, -1.107256457e-06, -4.188577019e-07, 2.189513074e-06, 1.052363446e-06, -9.750325286e-07),
}  # fmt: skip


def rows(d7, d15, d25, d30, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (22.235, 0.335, 1.855037),  # 1
        (10.1399, 1.473, 1.498457),
        (557.6586, 0.017, None),
        (10.6029, 0.968, 1.663711),
        (38.4323, 0.017, None),  # 5
        (8.1635, 0.878, 1.690561),
        (20.2193, d7, None),
        (19.2225, 0.134, 1.88814),
        (1.8148, 0.943, None),
        (-7.7011, 0.619, 1.85889),  # 10
        (-2.7643, 0.136, 1.757649),
        (4.7078, 0.017, None),
        (3.044, 0.647, 1.664178),
        (35.3394, 0.134, 1.885089),
        (16.2065, d15, None),  # 15
        (INF, 0.591, None),
        (4.17, 0.134, 1.882643),
        (2.4166, 0.439, 1.858795),
        (9.1742, 0.167, None),
        (-153.5914, 0.26, 1.694165),  # 20
        (8.8341, 0.526, None),
        (4.7972, 0.549, 1.492018),
        (-2.8623, 0.133, None),
        (-11.9747, 0.134, 1.711685),
        (3.6483, d25, None),  # 25
        (-3.136, 0.134, 1.673818),
        (4.8311, 0.656, 1.569635),
        (-3.0312, 0.017, None),
        (3.4644, 0.674, 1.60971),
        (-6.2464, d30, None),  # 30
        (130.2962, 0.181, 1.489148),
        (-143.1984, 0.084, None),
        (INF, 4.017, 1.607181),
        (INF, 0.845, 1.51825),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7221511B2/embodiment-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
