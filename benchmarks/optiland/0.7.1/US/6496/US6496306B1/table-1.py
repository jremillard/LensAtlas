"""Lithography lens with a mirror, 193 nm, NA 0.7, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 46
EPD = 1.0  # no value depends on it
DISTANCE = 40.0  # of the object

ROWS = [  # radius, thickness, index
    (433.823, 20.0, 1.560289),  # 1
    (INF, 362.798, None),
    (371.257, 25.0, 1.560289),
    (855.824, 216.212, None),
    (-242.813, 15.0, 1.560289),  # 5
    (-957.702, 29.987, None),
    (-191.563, 15.0, 1.560289),
    (-420.744, 12.0, None),
    (-267.741, -12.0, "mirror"),
    (-420.744, -15.0, 1.560289),  # 10
    (-191.563, -29.987, None),
    (-957.702, -15.0, 1.560289),
    (-242.813, -216.212, None),
    (855.824, -25.0, 1.560289),
    (371.257, -281.798, None),  # 15
    (INF, 141.534, "mirror"),
    (341.605, 45.0, 1.560289),
    (-302.39, 0.266, None),
    (-314.725, 15.0, 1.560289),
    (-535.921, 21.847, None),  # 20
    (-293.712, 15.0, 1.560289),
    (242.074, 2.808, None),
    (253.649, 50.0, 1.560289),
    (-418.716, 1.0, None),
    (387.621, 32.0, 1.560289),  # 25
    (INF, 23.536, None),
    (338.439, 20.0, 1.560289),
    (180.073, 56.252, None),
    (-200.452, 17.0, 1.560289),
    (-406.872, 1.0, None),  # 30
    (830.485, 35.0, 1.560289),
    (-406.246, 137.396, None),
    (564.466, 32.0, 1.560289),
    (-1292.8, 1.0, None),
    (288.764, 22.0, 1.560289),  # 35
    (169.297, 57.016, None),
    (-189.642, 28.572, 1.560289),
    (-398.135, 81.777, None),
    (-476.268, 32.0, 1.560289),
    (-238.618, 1.0, None),  # 40
    (505.664, 17.0, 1.560289),
    (259.77, 13.056, None),
    (455.636, 38.0, 1.560289),
    (-469.418, 1.0, None),
    (236.178, 15.0, 1.560289),  # 45
    (145.03, 2.543, None),
    (149.636, 45.0, 1.560289),
    (1347.2, 1.0, None),
    (138.086, 29.0, 1.560289),
    (273.919, 16.837, None),  # 50
    (-2450.8, 36.643, 1.560289),
    (114.868, 12.598, None),
    (183.269, 33.0, 1.560289),
    (-427.093, 0.1, None),
    (119.177, 56.567, 1.560289),  # 55
    (352.582, 0.1, None),
    (176.817, 42.544, 1.560289),
    (-263.402, 15.0, None),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6496306B1/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
