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
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.031317, -2.764e-07, -2.7204e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2049, 1.51633),  # 1
    (INF, 0.1366, None),
    (INF, 0.1366, 1.788),
    (0.8904, 0.2049, None),
    (INF, 0.5308, 1.788),  # 5
    (INF, 2.884, 1.788),
    (-2.2026, 0.2049, None),
    (-12.5008, 1.3249, 1.64),
    (-1.161, 0.3415, 1.84666),
    (-1.9261, 0.9644, None),  # 10
    (5.0616, 0.3415, 1.72825),
    (13.1778, 1.3591, 1.7725),
    (4.1719, 2.7319, None),
    (7.7687, 16.3911, 1.62004),
    (INF, 1.1542, None),  # 15
    (10.5559, 1.8099, 1.6516),
    (-2.3849, 0.922, 1.8061),
    (-5.3271, 1.9191, None),
    (INF, 16.3911, 1.62004),
    (-7.7687, 2.7319, None),  # 20
    (7.7687, 16.3911, 1.62004),
    (INF, 1.1542, None),
    (10.5559, 1.8099, 1.6516),
    (-2.3849, 0.922, 1.8061),
    (-5.3271, 1.9191, None),  # 25
    (INF, 16.3911, 1.62004),
    (-7.7687, 2.7319, None),
    (7.7687, 16.3911, 1.62004),
    (INF, 1.1542, None),
    (10.5559, 1.8099, 1.6516),  # 30
    (-2.3849, 0.922, 1.8061),
    (-5.3271, 1.9191, None),
    (INF, 16.3911, 1.62004),
    (-7.7687, 2.7319, None),
    (7.7687, 16.3911, 1.62004),  # 35
    (INF, 1.1542, None),
    (10.5559, 1.8099, 1.6516),
    (-2.3849, 0.922, 1.8061),
    (-5.3271, 1.9191, None),
    (INF, 16.3911, 1.62004),  # 40
    (-7.7687, 2.7319, None),
    (7.7687, 16.3911, 1.62004),
    (INF, 1.1542, None),
    (10.5559, 1.8099, 1.6516),
    (-2.3849, 0.922, 1.8061),  # 45
    (-5.3271, 1.9191, None),
    (INF, 14.8066, 1.62004),
    (INF, 1.482, 1.51633),
    (-17.2332, 1.359331, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-5")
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
