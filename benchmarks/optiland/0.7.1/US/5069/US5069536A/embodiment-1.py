"""Zoom lens, 9 elements, 35 to 70 mm, f/3.68 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d14, d18
    1: (2.815, 13.905, 6.002316),
    2: (10.581, 6.139, 21.169193),
    3: (16.151, 0.568, 41.204948),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -9.7451e-05, -1.8667e-07, -2.5691e-08),
}  # fmt: skip


def rows(d3, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (22.153, 1.7, 1.80518),  # 1
        (14.505, 4.5, 1.8044),
        (22.776, d3, None),
        (-36.965, 1.04, 1.81554),
        (158.528, 0.67, None),  # 5
        (41.637, 2.32, 1.68893),
        (-61.703, 1.41, None),
        (INF, 2.58, None),
        (86.958, 1.91, 1.62299),
        (-28.6, 1.48, None),  # 10
        (-11.451, 1.0, 1.58362),
        (82.885, 1.0, None),
        (516.473, 3.44, 1.67003),
        (-11.622, d14, None),
        (-27.986, 3.99, 1.58144),  # 15
        (-17.104, 2.81, None),
        (-16.978, 1.54, 1.7725),
        (-430.872, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5069536A/embodiment-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
