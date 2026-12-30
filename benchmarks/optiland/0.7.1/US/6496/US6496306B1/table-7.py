"""Lithography lens with a mirror, 193 nm, NA 0.7, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 53
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ROWS = [  # radius, thickness, index
    (355.625, 15.0, 1.560289),  # 1
    (INF, 477.919, None),
    (621.321, 30.0, 1.560289),
    (17349.0, 15.577, None),
    (-522.771, 15.0, 1.560289),  # 5
    (7450.061, 28.795, None),
    (-279.969, 15.0, 1.560289),
    (-692.552, 26.633, None),
    (-231.205, 15.0, 1.560289),
    (-419.76, 13.994, None),  # 10
    (-283.256, -13.994, "mirror"),
    (-419.76, -15.0, 1.560289),
    (-231.205, -26.633, None),
    (-692.552, -15.0, 1.560289),
    (-279.969, -28.795, None),  # 15
    (7450.061, -15.0, 1.560289),
    (-522.771, -15.577, None),
    (17349.0, -30.0, 1.560289),
    (621.321, -384.919, None),
    (INF, 103.131, "mirror"),  # 20
    (363.52, 35.0, 1.560289),
    (-312.546, 19.745, None),
    (-203.46, 15.0, 1.560289),
    (417.901, 4.913, None),
    (637.371, 44.999, 1.560289),  # 25
    (-299.66, 1.0, None),
    (670.513, 36.0, 1.560289),
    (-607.949, 99.443, None),
    (409.543, 20.0, 1.560289),
    (184.175, 56.726, None),  # 30
    (-190.739, 18.0, 1.560289),
    (-300.666, 1.0, None),
    (2541.548, 35.0, 1.560289),
    (-423.211, 82.343, None),
    (529.976, 40.0, 1.560289),  # 35
    (-575.433, 1.0, None),
    (338.904, 22.0, 1.560289),
    (161.992, 77.036, None),
    (-180.232, 20.0, 1.560289),
    (-286.886, 60.23, None),  # 40
    (1358.39, 50.0, 1.560289),
    (-310.335, 1.0, None),
    (299.546, 17.0, 1.560289),
    (185.33, 22.475, None),
    (318.393, 15.0, 1.560289),  # 45
    (240.343, 11.47, None),
    (351.936, 35.0, 1.560289),
    (-1892.972, 1.0, None),
    (241.744, 18.5, 1.560289),
    (201.167, 6.992, None),  # 50
    (233.761, 35.0, 1.560289),
    (1187.547, 0.0, None),
    (INF, 6.993, None),
    (173.633, 65.0, 1.501436),
    (-647.63, 0.1, None),  # 55
    (-1026.314, 15.0, 1.560289),
    (134.041, 12.672, None),
    (177.508, 43.0, 1.560289),
    (-552.796, 0.1, None),
    (111.087, 82.051, 1.501436),  # 60
    (366.445, 0.1, None),
    (201.556, 9.977, 1.501436),
    (INF, 15.0, None),  # 63
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6496306B1/table-7")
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
