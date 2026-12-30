"""Zoom lens, 19 elements, 16 to 192 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d16, d19, d33
    1: (6.521, 71.839, 3.366, 23.884033),
    2: (51.296, 16.4, 14.031, 23.88364),
    3: (73.202, 5.161, 3.363, 23.883346),
}


def rows(d8, d16, d19, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (333.278, 3.5, 1.7552),  # 1
        (106.745, 4.3, None),
        (126.369, 15.0, 1.618),
        (2112.235, 0.2, None),
        (123.752, 15.0, 1.618),  # 5
        (-416.781, 0.2, None),
        (75.824, 9.0, 1.618),
        (92.28, d8, None),
        (-160.255, 4.0, 1.6968),
        (-100.0, 1.5, 1.58921),  # 10
        (39.727, 3.5, None),
        (394.901, 1.5, 1.63854),
        (30.277, 4.0, None),
        (-71.461, 1.0, 1.51633),
        (25.23, 3.5, 1.78472),  # 15
        (83.906, d16, None),
        (-46.646, 1.2, 1.51633),
        (29.574, 2.8, 1.53256),
        (218.51, d19, None),
        (151.155, 2.5, 1.51633),  # 20
        (-61.058, 0.1, None),
        (77.522, 2.5, 1.51633),
        (-542.892, 1.809, None),
        (35.861, 17.0, 1.51633),
        (-27.784, 1.8, 1.783),  # 25
        (-98.518, 0.5, None),
        (32.787, 13.0, 1.51633),
        (73.584, 1.8, 1.80518),
        (19.69, 18.0, None),
        (61.395, 5.0, 1.51633),  # 30
        (-96.179, 0.5, None),
        (40.523, 3.0, 1.51633),
        (-576.814, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4113356A/embodiment-10")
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
