"""Miniature camera lens, 6 elements, 3.87 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-18.277, 0.191789, -0.189726, 0.188618, -0.0973631, 0.0472165, -0.0285768),
    2: (-1.0, -0.016302, 0.0380545, -0.129, 0.396421, -0.562962, 0.320589),
    4: (-12.1404, -0.0501679, -0.0815397, 0.288822, -1.03025, 1.41232, -0.699005),
    5: (-1.0, -0.151877, -0.128738, 0.0880583, -0.402823, 0.454029, -0.116216),
    6: (-1.0, -0.206738, -0.138152, 0.260074, -0.505031, 0.350501, 0.0),
    7: (50.0, -0.126479, -0.0370087, 0.103657, -0.0889162, 0.0139116, 0.0),
    8: (-50.0, -0.0700177, 0.0493941, -0.20558, 0.274126, -0.194034, 0.0473734),
    9: (0.564394, -0.0489152, 0.0118427, -0.00576545, -0.0071606, 0.0, 0.0),
    10: (0.202874, 0.0487853, 0.0082637, 0.00267704, 0.00326837, 0.0, 0.0),
    11: (-3.51178, -0.117333, 0.153898, -0.135653, 0.0694703, -0.0146465, 0.000742093),
    12: (-1.0, -0.064368, -0.0185155, 0.00733201, -0.00179664, -8.6873e-05, 0.000116993),
    13: (-6.87251, -0.0652552, 0.0229997, -0.0078296, 0.00158772, -0.000192529, 1.05196e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.29938, 0.39, 1.535),  # 1
    (6.0426, 0.065, None),
    (INF, 0.052, None),
    (3.9571, 0.397, 1.53),
    (-623.63, 0.201, None),  # 5
    (-4.2704, 0.322, 1.634),
    (7.9614, 0.18, None),
    (17.7741, 0.708, 1.544),
    (-2.17652, 0.411, None),
    (-1.59177, 0.46, 1.544),  # 10
    (-0.92137, 0.215, None),
    (-10.1952, 0.679, 1.544),
    (1.14833, 0.7, None),
    (INF, 0.21, 1.517),
    (INF, 0.28, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477431B2/example-1")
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
