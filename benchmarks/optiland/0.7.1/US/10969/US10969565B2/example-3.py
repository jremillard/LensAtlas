"""Dot projector lens, 4 lenses, 4.49 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2288, 0.21828, -0.84239, 2.0193, -2.0745, 0.67952, 0.0, 0.0),
    2: (0.0, -3.2e-16, 4.65e-25, -2.7e-34, 8.01e-44, -1.3e-53, 1.02e-63, -3.3e-74),
    3: (0.0, -0.78373, 13.882, -295.68, 2312.4, -6998.4, 9225.0, -4456.3),
    4: (-2.7217, 1.5988, -2.7821, 25.12, -64.877, 71.942, -36.901, 7.2038),
    5: (-60.0, -0.27637, 0.84123, -0.4849, 0.13481, -0.01993, 0.001506, -4.6e-05),
    6: (3.1659, -0.37548, -1.9231, 17.355, -58.802, 115.41, -117.17, 46.13),
    7: (3.7759, -0.42447, -0.80749, 7.5516, -15.598, 6.5587, 26.534, -30.344),
    8: (-0.6658, -0.08869, -0.0465, 0.02537, -0.16914, 0.68726, -1.2376, 0.90872),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8353, 0.553, 1.63),  # 1
    (4.2803, 0.6475, None),
    (-0.6368, 0.22, 1.63),
    (1.301, 0.4514, None),
    (-2.4454, 0.3875, 1.62),  # 5
    (-1.579, 0.035, None),
    (-1.8471, 0.5456, 1.76),
    (-1.0145, -0.3776, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969565B2/example-3")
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
