"""Miniature camera lens, 3 elements, 3.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1971, 0.012319, 0.037947, -0.19381, 1.0504, -3.2546, 6.3644, -7.5661, 5.0445, -1.4481),
    2: (11.1786, 0.030785, -0.02263, 0.12698, -0.45658, 0.60715, 0.333, -2.4165, 3.132, -1.4695),
    3: (-98.9559, -0.99775, 11.166, -113.12, 873.93, -4906.9, 18679.0, -45100.0, 61734.0, -36244.0),
    4: (-99.0, 0.54455, -0.47677, 3.5692, -33.203, 163.72, -435.42, 530.15, 46.745, -323.93),
    5: (19.8781, 0.15565, -0.52177, 2.1161, -6.7654, 15.131, -21.955, 19.517, -9.6009, 1.9932),
    6: (-5.3078, 0.049992, -0.56897, 2.0109, -4.9764, 8.137, -8.3543, 5.0476, -1.5656, 0.17394),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0586, 0.6544, 1.53),  # 1
    (3.9977, 0.7161, None),
    (-2.1496, 0.3431, 1.62),
    (-17.3495, 0.519, None),
    (8.0787, 0.389, 1.53),  # 5
    (3.9131, 0.4684, None),
    (INF, 0.21, 1.52),
    (INF, 0.4, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11194125B2/table-10")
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
