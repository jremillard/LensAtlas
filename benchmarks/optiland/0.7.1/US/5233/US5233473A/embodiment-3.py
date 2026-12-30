"""Rigid endoscope, objective and five relay lenses, field 100 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.042  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.022391, -6.341e-09, 6.9384e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.225, 1.51633),  # 1
    (INF, 0.15, None),
    (INF, 0.15, 1.788),
    (0.5376, 0.225, None),
    (INF, 0.6378, 1.788),  # 5
    (INF, 3.1128, 1.788),
    (-1.914, 0.075, None),
    (69.6402, 1.3277, 1.63854),
    (-1.2752, 0.5251, 1.84666),
    (-1.9409, 0.5034, None),  # 10
    (20.3978, 0.5251, 1.72825),
    (1.9913, 1.0427, 1.7725),
    (3.3243, 3.0005, None),
    (8.5327, 18.0031, 1.62004),
    (INF, 1.2677, None),  # 15
    (11.594, 1.9878, 1.6516),
    (-2.6194, 1.0127, 1.8061),
    (-5.851, 2.1079, None),
    (INF, 18.0031, 1.62004),
    (-8.5327, 3.0005, None),  # 20
    (8.5327, 18.0031, 1.62004),
    (INF, 1.2677, None),
    (11.594, 1.9878, 1.6516),
    (-2.6194, 1.0127, 1.8061),
    (-5.851, 2.1079, None),  # 25
    (INF, 18.0031, 1.62004),
    (-8.5327, 3.0005, None),
    (8.5327, 18.0031, 1.62004),
    (INF, 1.2677, None),
    (11.594, 1.9878, 1.6516),  # 30
    (-2.6194, 1.0127, 1.8061),
    (-5.851, 2.1079, None),
    (INF, 18.0031, 1.62004),
    (-8.5327, 3.0005, None),
    (8.5327, 18.0031, 1.62004),  # 35
    (INF, 1.2677, None),
    (11.594, 1.9878, 1.6516),
    (-2.6194, 1.0127, 1.8061),
    (-5.851, 2.1079, None),
    (INF, 18.0031, 1.62004),  # 40
    (-8.5327, 3.0005, None),
    (8.5327, 18.0031, 1.62004),
    (INF, 1.2677, None),
    (11.594, 1.9878, 1.6516),
    (-2.6194, 1.0127, 1.8061),  # 45
    (-5.851, 2.1079, None),
    (INF, 16.2628, 1.62004),
    (INF, 1.6278, 1.51633),
    (-18.928, 1.578153, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-3")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image_height"] = None  # this program cannot calculate it
out["distortion"] = None  # this program cannot calculate it
print(json.dumps(out))
