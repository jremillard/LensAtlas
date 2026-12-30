"""Rigid endoscope, objective and five relay lenses, field 60 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.048214, 0.0048474, -0.01805),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2229, 1.51633),  # 1
    (INF, 0.1486, None),
    (INF, 0.1486, 1.788),
    (0.4928, 0.2229, None),
    (INF, 0.6272, 1.788),  # 5
    (INF, 1.8617, 1.788),
    (-1.8904, 0.2229, None),
    (3.6973, 1.4413, 1.64),
    (-1.0904, 0.3715, 1.84666),
    (-2.0668, 1.3967, None),  # 10
    (-1.2392, 0.3715, 1.72825),
    (INF, 1.4785, 1.7725),
    (-1.8872, 2.9718, None),
    (8.451, 17.8306, 1.62004),
    (INF, 1.2556, None),  # 15
    (11.4829, 1.9688, 1.6516),
    (-2.5944, 1.003, 1.8061),
    (-5.7949, 2.0877, None),
    (INF, 17.8306, 1.62004),
    (-8.451, 2.9718, None),  # 20
    (8.451, 17.8306, 1.62004),
    (INF, 1.2556, None),
    (11.4829, 1.9688, 1.6516),
    (-2.5944, 1.003, 1.8061),
    (-5.7949, 2.0877, None),  # 25
    (INF, 17.8306, 1.62004),
    (-8.451, 2.9718, None),
    (8.451, 17.8306, 1.62004),
    (INF, 1.2556, None),
    (11.4829, 1.9688, 1.6516),  # 30
    (-2.5944, 1.003, 1.8061),
    (-5.7949, 2.0877, None),
    (INF, 17.8306, 1.62004),
    (-8.451, 2.9718, None),
    (8.451, 17.8306, 1.62004),  # 35
    (INF, 1.2556, None),
    (11.4829, 1.9688, 1.6516),
    (-2.5944, 1.003, 1.8061),
    (-5.7949, 2.0877, None),
    (INF, 17.8306, 1.62004),  # 40
    (-8.451, 2.9718, None),
    (8.451, 17.8306, 1.62004),
    (INF, 1.2556, None),
    (11.4829, 1.9688, 1.6516),
    (-2.5944, 1.003, 1.8061),  # 45
    (-5.7949, 2.0877, None),
    (INF, 16.107, 1.62004),
    (INF, 1.6122, 1.51633),
    (-18.7467, 1.467855, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-9")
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
