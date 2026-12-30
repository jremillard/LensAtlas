"""Miniature camera lens, 4 elements, 2.77 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.7179, 0.00094183, -0.035073, 0.52869, -3.8901, 10.735, -14.059, 6.8164),
    2: (39.8476, -0.027337, -1.2398, 9.9925, -48.582, 128.62, -177.18, 98.971),
    4: (76.2814, -0.30312, 0.39173, -7.4034, 37.322, -98.884, 131.36, -67.044),
    5: (99.0, -0.17138, 0.34065, -4.6902, 17.696, -35.223, 35.846, -14.146),
    6: (-0.6841, 0.62725, -1.004, -0.089468, 3.0021, -5.1823, 5.0135, -2.2328),
    7: (-2.5998, -0.22743, -0.13536, 1.3259, -4.2857, 6.6259, -4.6342, 1.1988),
    8: (-0.7437, -0.2437, 0.12828, -0.048259, 0.012012, -0.0019278, 0.00016214, -4.4763e-06),
    9: (-7.3145, -0.043387, 0.0063912, 0.00094708, 0.00019733, -0.00033284, 6.7515e-05, -4.3916e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5365, 0.4144, 1.53),  # 1
    (6.0104, 0.0372, None),
    (INF, 0.4867, None),
    (-10.4, 0.235, 1.53),
    (-16.5645, 0.3721, None),  # 5
    (-0.732, 0.4002, 1.62),
    (-0.6956, 0.035, None),
    (1.3837, 0.5707, 1.62),
    (0.9933, 0.4959, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.7108, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112589B2/table-10")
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
