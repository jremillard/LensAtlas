"""Lithography lens with a concave mirror, 193 nm, NA 0.6, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ROWS = [  # radius, thickness, index
    (-497.618, 20.0, 1.560194),  # 1
    (-875.94, 0.5, None),
    (337.655, 20.0, 1.560194),
    (-950.51, 0.5, None),
    (279.194, 20.715, 1.560194),  # 5
    (-1596.131, 50.228, None),
    (-442.564, 20.0, 1.560194),
    (182.303, 21.885, None),
    (-267.157, 20.0, 1.560194),
    (490.095, 24.76, None),  # 10
    (-152.766, 25.567, 1.560194),
    (-929.646, 18.053, None),
    (-251.508, 24.406, 1.560194),
    (-200.005, 0.5, None),
    (13855.562, 39.787, 1.501375),  # 15
    (-241.464, 0.5, None),
    (1728.652, 35.323, 1.560194),
    (-375.728, 115.0, None),
    (INF, -115.0, "mirror"),
    (-3357.182, -30.0, 1.560194),  # 20
    (2081.751, -70.0, None),
    (INF, -100.0, 1.560194),
    (INF, 100.0, "mirror"),
    (INF, 2.0, None),
    (INF, 12.0, 1.560194),  # 25
    (INF, 25.653, None),
    (-247.315, 20.0, 1.560194),
    (-806.848, 4.137, None),
    (-615.891, -4.137, "mirror"),
    (-806.848, -20.0, 1.560194),  # 30
    (-247.315, -25.653, None),
    (INF, -12.0, 1.560194),
    (INF, -2.0, None),
    (INF, -100.0, 1.560194),
    (INF, -100.0, 1.560194),  # 35
    (INF, -10.0, None),
    (INF, -10.0, None),
    (INF, -12.0, 1.560194),
    (INF, -0.5, None),
    (-216.191, -43.772, 1.501375),  # 40
    (460.928, -2.467, None),
    (420.85, -23.112, 1.560194),
    (-888.877, -0.5, None),
    (-396.225, -35.0, 1.501375),
    (1739.264, -0.5, None),  # 45
    (-204.053, -25.0, 1.501375),
    (-679.139, -0.5, None),
    (-144.496, -23.801, 1.501375),
    (-404.349, -10.7, None),
    (1098.048, -45.0, 1.560194),  # 50
    (-74.633, -1.798, None),
    (-75.091, -25.467, 1.501375),
    (-766.11, -0.5, None),
    (-138.815, -45.0, 1.560194),
    (4034.485, -17.0, None),  # 55
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805357A/table-3")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
