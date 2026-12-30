"""Miniature camera lens, 6 elements, 3.521 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.28605, -0.024632147, -0.011915707, -0.014374934, 0.026988075, 0.000675673, -0.006328422, -0.010958115),
    2: (3.9093, -0.019196667, -0.063645479, 0.041712623, 0.014160237, -0.025428643, -0.031392294, 0.007041104),
    3: (6.9681, 0.004390442, -0.05773888, -0.042766645, 0.021854501, -0.007697316, 0.013610121, -0.05881788),
    4: (-1410.0, -0.064712538, 0.023930394, -0.12878832, 0.059608146, 0.009313784, -0.013613826, 0.000234132),
    5: (-8.6495, -0.14916592, 0.030563043, -0.025929187, -0.032659753, 0.083933791, -0.033523781, 0.000932337),
    6: (-10.138, -0.01844865, 0.036869916, -0.13444529, 0.20262925, -0.12315322, 0.033482669, -0.004209833),
    7: (-37.781, 0.005635777, -0.01454191, 0.066678353, -0.05599582, -0.002572796, 0.024918266, -0.008930515),
    8: (775.42, -0.019088343, -0.080592539, 0.12575788, -0.096742868, 0.042909787, -0.006455133, -0.000273614),
    9: (-82.748, 0.14436855, -0.29319159, 0.39421011, -0.43870794, 0.30533291, -0.11603451, 0.017831618),
    10: (-4.7403, -0.094051849, 0.21147385, -0.26272028, 0.17431427, -0.065247621, 0.0127, -0.000978),
    11: (-12.019, -0.094051849, 0.03086487, -0.003192124, 4.93737e-05, 4.21e-05, 1.52e-06, -9.76e-07),
    12: (-6.1022, -0.13778602, 0.01593342, -0.002680379, 0.000183426, 2.79e-06, -6.44e-07, -3.32e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.551, 0.235, 1.519),  # 1
    (2.984, 0.052, None),
    (3.042, 0.644, 1.6154),
    (27.631, 0.061, None),
    (3.539, 0.228, 1.6017),  # 5
    (2.371, 0.181, None),
    (5.747, 0.535, 1.5566),
    (-38.53, 0.496, None),
    (-4.075, 0.451, 1.7076),
    (-6.313, 0.082, None),  # 10
    (1.629, 0.967, 1.7516),
    (1.356048, 0.433, None),
    (INF, 0.21, 1.5168),
    (INF, 0.426, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10795129B2/embodiment-2")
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
