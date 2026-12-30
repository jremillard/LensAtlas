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
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.018567, 9.377e-08, 1.4179e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2285, 1.51633),  # 1
    (INF, 0.1524, None),
    (INF, 0.1524, 1.788),
    (0.7016, 0.2285, None),
    (INF, 0.7016, 1.788),  # 5
    (INF, 3.1075, 1.788),
    (-1.8861, 0.0762, None),
    (-10.5334, 1.0742, 1.64),
    (-1.2951, 0.7847, 1.84666),
    (-2.0817, 0.7364, None),  # 10
    (3.9154, 0.4495, 1.72825),
    (1.2066, 0.7847, 1.7725),
    (2.1283, 3.0473, None),
    (8.6656, 18.2835, 1.62004),
    (INF, 1.2875, None),  # 15
    (11.7746, 2.0188, 1.6516),
    (-2.6603, 1.0284, 1.8061),
    (-5.9421, 2.1407, None),
    (INF, 18.2835, 1.62004),
    (-8.6656, 3.0473, None),  # 20
    (8.6656, 18.2835, 1.62004),
    (INF, 1.2875, None),
    (11.7746, 2.0188, 1.6516),
    (-2.6603, 1.0284, 1.8061),
    (-5.9421, 2.1407, None),  # 25
    (INF, 18.2835, 1.62004),
    (-8.6656, 3.0473, None),
    (8.6656, 18.2835, 1.62004),
    (INF, 1.2875, None),
    (11.7746, 2.0188, 1.6516),  # 30
    (-2.6603, 1.0284, 1.8061),
    (-5.9421, 2.1407, None),
    (INF, 18.2835, 1.62004),
    (-8.6656, 3.0473, None),
    (8.6656, 18.2835, 1.62004),  # 35
    (INF, 1.2875, None),
    (11.7746, 2.0188, 1.6516),
    (-2.6603, 1.0284, 1.8061),
    (-5.9421, 2.1407, None),
    (INF, 18.2835, 1.62004),  # 40
    (-8.6656, 3.0473, None),
    (8.6656, 18.2835, 1.62004),
    (INF, 1.2875, None),
    (11.7746, 2.0188, 1.6516),
    (-2.6603, 1.0284, 1.8061),  # 45
    (-5.9421, 2.1407, None),
    (INF, 16.5161, 1.62004),
    (INF, 1.6531, 1.51633),
    (-19.2228, 1.584864, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-2")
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
