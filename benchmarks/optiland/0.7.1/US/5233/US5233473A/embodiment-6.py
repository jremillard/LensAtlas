"""Rigid endoscope, objective and five relay lenses, field 86.4 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.049  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.025247, -5.7857e-09, 2.6734e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2426, 1.51633),  # 1
    (INF, 0.1617, None),
    (INF, 0.1617, 1.788),
    (0.8059, 0.2426, None),
    (INF, 0.6783, 1.788),  # 5
    (INF, 3.3652, 1.788),
    (-2.262, 0.0809, None),
    (11.5345, 1.1403, 1.64),
    (-1.3748, 0.833, 1.84666),
    (-2.448, 0.1662, None),  # 10
    (3.3994, 0.4771, 1.72825),
    (1.5146, 0.833, 1.7725),
    (2.0195, 3.2348, None),
    (9.199, 19.4089, 1.62004),
    (INF, 1.3667, None),  # 15
    (12.4993, 2.1431, 1.6516),
    (-2.824, 1.0918, 1.8061),
    (-6.3079, 2.2725, None),
    (INF, 19.4089, 1.62004),
    (-9.199, 3.2348, None),  # 20
    (9.199, 19.4089, 1.62004),
    (INF, 1.3667, None),
    (12.4993, 2.1431, 1.6516),
    (-2.824, 1.0918, 1.8061),
    (-6.3079, 2.2725, None),  # 25
    (INF, 19.4089, 1.62004),
    (-9.199, 3.2348, None),
    (9.199, 19.4089, 1.62004),
    (INF, 1.3667, None),
    (12.4993, 2.1431, 1.6516),  # 30
    (-2.824, 1.0918, 1.8061),
    (-6.3079, 2.2725, None),
    (INF, 19.4089, 1.62004),
    (-9.199, 3.2348, None),
    (9.199, 19.4089, 1.62004),  # 35
    (INF, 1.3667, None),
    (12.4993, 2.1431, 1.6516),
    (-2.824, 1.0918, 1.8061),
    (-6.3079, 2.2725, None),
    (INF, 19.4089, 1.62004),  # 40
    (-9.199, 3.2348, None),
    (9.199, 19.4089, 1.62004),
    (INF, 1.3667, None),
    (12.4993, 2.1431, 1.6516),
    (-2.824, 1.0918, 1.8061),  # 45
    (-6.3079, 2.2725, None),
    (INF, 17.5327, 1.62004),
    (INF, 1.7548, 1.51633),
    (-20.406, 1.689845, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-6")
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
