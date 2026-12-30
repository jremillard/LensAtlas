"""Dot projector lens, 4 lenses, 4.5 mm. Optiland 0.7.1.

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
    1: (-0.2975, 0.4805, -0.83005, 1.7007, 1.3699, -7.8838, 0.0, 0.0),
    2: (0.0, 0.41027, 1.4452, -18.285, 149.13, -911.89, 2431.9, -2251.9),
    3: (0.0, -1.0845, 1.5981, -167.35, 2964.3, -34588.0, 156390.0, -28757.0),
    4: (-15.3262, 2.9957, -18.077, 223.44, -2864.0, 28388.0, -168520.0, 433260.0),
    5: (-60.0, -0.20589, 0.281, 10.381, -76.181, 281.53, -490.59, 325.76),
    6: (4.5927, 0.17615, -5.6099, 55.872, -284.63, 777.72, -1082.7, 622.31),
    7: (3.7862, 0.16034, -3.6484, 32.761, -158.11, 403.91, -521.48, 269.22),
    8: (-0.3875, -0.00021, -0.07851, 0.22691, -0.25163, -0.87662, 2.197, -1.4572),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.7924, 0.5878, 1.63),  # 1
    (4.0668, 0.4773, None),
    (-0.7131, 0.26, 1.63),
    (0.8912, 0.527, None),
    (-3.6367, 0.3856, 1.53),  # 5
    (-1.7447, 0.035, None),
    (-2.1148, 0.5573, 1.76),
    (-1.0671, -0.3465, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969565B2/example-1")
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
