"""Miniature camera lens, 7 elements, 3.563 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.87526

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.038111, -0.0022505, 0.12059, -0.50329, 1.2685, -1.9542, 1.917, -1.1459, 0.36567, -0.042217),
    3: (1100.0, -0.05915, 0.32376, -0.93557, 2.4784, -4.9401, 6.4813, -5.265, 2.4309, -0.49651),
    4: (-31.405, -0.061492, 0.36517, -1.6424, 5.7563, -13.851, 21.314, -20.18, 10.702, -2.4308),
    5: (0.0, -0.14414, 0.065118, -0.058007, 0.26379, -0.87783, 1.096, -0.56712, -0.03121, 0.10382),
    6: (0.0, -0.1571, -0.033407, 0.0038144, 0.096875, -0.30909, 0.23266, 0.036433, -0.10038, 0.043164),
    7: (850.0, -0.035917, -0.23208, 0.51919, -1.4348, 3.2549, -4.7704, 4.1522, -1.9012, 0.34931),
    8: (-534.28, 0.060996, -0.10361, 0.045508, -0.00096376, 0.0122, -0.0080774, 0.0, 0.0, 0.0),
    9: (567.72, -0.11735, 0.017002, -0.0021725, 0.0041618, -0.005196, 0.0016209, 0.0, 0.0, 0.0),
    10: (0.0, -0.092029, 0.038295, -0.017515, 0.0033063, -0.00088393, -0.00037346, 0.0, 0.0, 0.0),
    11: (-495.6, -0.078675, 0.085207, -0.079471, 0.08375, -0.057495, 0.02, -0.0027596, -0.00017052, 6.3873e-05),
    12: (-32.723, 0.086545, -0.30982, 0.41666, -0.35525, 0.18383, -0.054421, 0.0081429, -0.00042259, -6.7818e-06),
    13: (0.0, 0.015616, 0.007606, -0.018131, 0.0066246, -0.00055138, -0.00024003, 5.5883e-05, -1.8442e-06, -2.2278e-07),
    14: (-2.7743, -0.25302, 0.1298, -0.039505, 0.0072981, -0.0008415, 5.8924e-05, -3.6725e-06, 2.5791e-07, -5.4539e-10),
    15: (-0.8291, -0.28492, 0.16764, -0.079519, 0.026465, -0.0056069, 0.0006978, -4.4064e-05, 7.0139e-07, 3.5935e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.077, 0.23, 1.545),  # 1
    (INF, 0.258, 1.545),  # 2: stop
    (2238.251, 0.032, None),
    (3.053, 0.273, 1.661),
    (1.837, 0.365, None),  # 5
    (21.22, 0.238, 1.64),
    (34.553, 0.031, None),
    (-14.43, 0.588, 1.545),
    (-38.361, 0.118, None),
    (3.77, 0.317, 1.535),  # 10
    (4.865, 0.141, None),
    (1.984, 0.97, 1.535),
    (7.899, 0.506, None),
    (2.990298122, 0.075, 2.104),
    (2.025244135, 0.201, None),  # 15
    (INF, 0.11, 2.1042),
    (INF, 0.486, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10295794B2/embodiment-7")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=38.89)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
