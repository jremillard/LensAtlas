"""Zoom lens, 11 elements, 28.8 to 83 mm, f/4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18, d22
    1: (13.1479, 0.8511, 11.4567, 9.1226),
    2: (7.6479, 6.3511, 4.053, 28.0754),
    3: (1.1479, 12.8511, 0.5345, 49.7131),
}


def rows(d4, d12, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (31.1891, 1.5, 1.6968),  # 1
        (13.0801, 4.5, None),
        (15.6988, 3.0, 1.80518),
        (18.9336, d4, None),
        (21.7135, 2.3, 1.65844),  # 5
        (68.6147, 0.1, None),
        (14.4899, 2.2, 1.6228),
        (21.7186, 1.1, None),
        (-3038.8263, 1.0, 1.80518),
        (20.0592, 1.0, None),  # 10
        (547.9474, 2.1, 1.6968),
        (-24.5654, d12, None),
        (INF, 2.1, None),
        (131.2018, 3.3, 1.56883),
        (-10.0662, 1.0, 1.806),  # 15
        (-16.2873, 1.4, None),
        (-7.1404, 1.6, 1.74443),
        (-7.951, d18, None),
        (-25.4488, 2.0, 1.80518),
        (-16.4397, 3.0, None),  # 20
        (-15.6213, 1.2, 1.84042),
        (-3799.8198, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5406416A/embodiment-5")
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
