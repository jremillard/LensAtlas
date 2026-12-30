"""Zoom lens, 12 elements, 39.03 to 84 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d23
    1: (1.55, 6.817, 15.018, 9.940326),
    2: (6.568, 5.252, 8.553, 23.438563),
    3: (13.44, 3.306, 3.116, 39.109975),
}


def rows(d5, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (1000.0, 1.5, 1.84666),  # 1
        (54.037, 3.5, 1.6968),
        (685.901, 0.15, None),
        (30.109, 3.6, 1.51741),
        (-735.755, d5, None),  # 5
        (-49.662, 1.219, 1.7725),
        (19.014, 3.001, 1.80518),
        (94.078, 1.292, None),
        (-26.594, 1.18, 1.72916),
        (-46.031, d10, None),  # 10
        (INF, 2.0, None),
        (39.181, 1.708, 1.67607),
        (-46.68, 0.15, None),
        (23.666, 2.521, 1.58144),
        (-30.712, 0.941, None),  # 15
        (-21.719, 1.603, 1.80518),
        (24.143, 2.484, None),
        (45.176, 3.266, 1.56732),
        (-21.874, d19, None),
        (-26.797, 2.72, 1.68893),  # 20
        (-16.928, 3.0, None),
        (-15.303, 1.295, 1.7725),
        (-510.056, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4822152A/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
