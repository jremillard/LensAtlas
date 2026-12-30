"""Zoom lens, 16 elements, 97 to 41 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d15, d33
    1: (48.053, 5.0, 3.5, 10.202052),
    2: (24.111, 33.05, 9.392, 10.201966),
    3: (1.0, 65.188, 10.365, 10.201832),
}


def rows(d5, d11, d15, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (307.976, 4.5, 1.80518),  # 1
        (123.281, 8.8, 1.62041),
        (-859.247, 0.3, None),
        (106.105, 6.5, 1.62041),
        (505.623, d5, None),  # 5
        (174.902, 3.5, 1.497),
        (38.299, 15.5, None),
        (-148.257, 2.5, 1.497),
        (77.144, 0.3, None),
        (62.452, 5.0, 1.74),  # 10
        (156.006, d11, None),
        (-50.652, 1.5, 1.497),
        (40.554, 3.0, None),
        (45.905, 3.0, 1.7495),
        (103.038, d15, None),  # 15
        (121.291, 3.0, 1.6968),
        (-106.671, 0.3, None),
        (INF, 0.3, None),
        (45.893, 5.2, 1.62041),
        (-62.585, 1.5, 1.70154),  # 20
        (108.002, 1.8, None),
        (274.767, 1.7, 1.5168),
        (37.738, 46.0, None),
        (252.709, 11.0, 1.497),
        (-39.366, 1.5, None),  # 25
        (-38.598, 2.8, 1.7495),
        (-95.968, 0.3, None),
        (770.879, 6.0, 1.497),
        (-80.76, 0.3, None),
        (115.076, 6.0, 1.497),  # 30
        (-273.497, 5.0, None),
        (INF, 102.5, 1.5168),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028715A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
