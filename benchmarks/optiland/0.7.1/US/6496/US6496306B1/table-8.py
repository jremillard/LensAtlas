"""Lithography lens with a mirror, 157 nm, NA 0.7, table 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 54
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ROWS = [  # radius, thickness, index
    (509.596, 16.0, 1.560052),  # 1
    (-1709.182, 512.77, None),
    (559.504, 35.0, 1.560052),
    (-1229.46, 18.117, None),
    (-727.847, 15.0, 1.560052),  # 5
    (1261.26, 27.332, None),
    (-297.498, 15.0, 1.560052),
    (-1565.15, 32.707, None),
    (-205.835, 15.0, 1.560052),
    (-396.253, 12.181, None),  # 10
    (-279.103, -12.181, "mirror"),
    (-396.253, -15.0, 1.560052),
    (-205.835, -32.707, None),
    (-1565.15, -15.0, 1.560052),
    (-297.498, -27.332, None),  # 15
    (1261.26, -15.0, 1.560052),
    (-727.847, -18.117, None),
    (-1229.46, -35.0, 1.560052),
    (559.504, -420.578, None),
    (INF, 73.026, "mirror"),  # 20
    (INF, 34.034, None),
    (341.07, 28.0, 1.560052),
    (-1505.473, 32.408, None),
    (969.048, 18.0, 1.560052),
    (-805.764, 37.523, None),  # 25
    (-248.947, 15.0, 1.560052),
    (286.272, 5.893, None),
    (307.931, 45.973, 1.560052),
    (-386.903, 1.0, None),
    (1003.377, 28.29, 1.560052),  # 30
    (-945.839, 20.042, None),
    (397.781, 19.0, 1.560052),
    (197.943, 53.2, None),
    (-231.06, 17.0, 1.560052),
    (-406.748, 1.0, None),  # 35
    (878.953, 40.0, 1.560052),
    (-351.0, 100.639, None),
    (481.08, 30.0, 1.560052),
    (11551.73, 1.0, None),
    (282.768, 20.0, 1.560052),  # 40
    (179.88, 51.341, None),
    (-217.737, 19.0, 1.560052),
    (-511.417, 127.776, None),
    (-377.857, 29.786, 1.560052),
    (-241.099, 1.0, None),  # 45
    (377.02, 17.0, 1.560052),
    (218.22, 11.262, None),
    (299.02, 43.0, 1.560052),
    (-943.927, 1.0, None),
    (228.02, 18.5, 1.560052),  # 50
    (168.921, 13.866, None),
    (263.149, 30.0, 1.560052),
    (-27570.214, 0.752, None),
    (INF, 8.754, None),
    (157.192, 36.0, 1.560052),  # 55
    (476.977, 13.281, None),
    (-5291.918, 20.0, 1.560052),
    (-428.7, 0.1, None),
    (-634.165, 34.624, 1.560052),
    (123.52, 10.454, None),  # 60
    (180.781, 33.303, 1.560052),
    (-732.821, 0.1, None),
    (115.913, 72.125, 1.560052),
    (3615.409, 0.1, None),
    (308.142, 25.802, 1.560052),  # 65
    (-500.0, 15.0, None),  # 66
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6496306B1/table-8")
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
