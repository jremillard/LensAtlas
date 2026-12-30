"""Lithography lens for 248 nm, NA 0.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 30  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 112.42  # of the object

ROWS = [  # radius, thickness, index
    (-918.01, 29.281, 1.5084),  # 1
    (-226.723, 1.015, None),
    (197.5077, 35.504, 1.5084),
    (-436.3992, 0.9, None),
    (401.4765, 25.145, 1.5084),  # 5
    (169.5548, 14.473, None),
    (-466.0571, 7.085, 1.5084),
    (220.0642, 25.179, None),
    (-2519.6149, 11.761, 1.5084),
    (225.1572, 46.41, None),  # 10
    (-83.4467, 11.744, 1.5084),
    (575.7315, 10.248, None),
    (4614.1788, 34.259, 1.5084),
    (-159.8067, 0.906, None),
    (630.2516, 42.049, 1.5084),  # 15
    (-224.442, 0.9, None),
    (525.5979, 27.738, 1.5084),
    (-577.7859, 0.9, None),
    (421.4433, 22.686, 1.5084),
    (-1393.5376, 0.9, None),  # 20
    (207.4893, 29.821, 1.5084),
    (827.0193, 58.785, None),
    (-787.7625, 8.546, 1.5084),
    (104.7597, 24.059, None),
    (-195.7892, 11.245, 1.5084),  # 25
    (291.7525, 60.021, None),
    (-75.8912, 11.56, 1.5084),
    (2363.2066, 11.58, None),
    (-287.0462, 22.5, 1.5084),
    (-145.9749, 1.348, None),  # 30
    (-5220.9017, 40.372, 1.5084),
    (-149.1133, 0.9, None),
    (669.4812, 34.56, 1.5084),
    (-352.4399, 0.9, None),
    (259.9778, 32.204, 1.5084),  # 35
    (2252.3734, 0.9, None),
    (168.0113, 28.182, 1.5084),
    (357.0361, 0.901, None),
    (111.0821, 74.558, 1.5084),
    (77.6094, 54.365, None),  # 40
    (48.1923, 18.0, 1.5084),
    (104.8219, 13.194, None),  # 42
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805344A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
