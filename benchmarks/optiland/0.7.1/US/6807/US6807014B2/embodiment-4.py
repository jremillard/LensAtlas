"""Zoom photo system for a microscope, 45 to 360 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d25
    1: (96.002, 3.887, 33.215),
    2: (53.833, 5.78, 73.491),
    3: (9.584, 64.922, 58.598),
}


def rows(d8, d12, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 121.0, None),  # 1
        (79.1185, 4.36, 1.48749),
        (-129.1452, 0.34, None),
        (134.8925, 4.2, 1.497),
        (-64.5941, 3.2, 1.834),  # 5
        (-1018.704, 47.545, None),
        (233.2438, 4.1, 1.48749),
        (-73.1117, d8, None),
        (INF, 1.0, None),
        (2190.8495, 2.17, 1.755),  # 10
        (15.5321, 1.5, 1.7847),
        (30.5669, d12, None),
        (23.3958, 3.1, 1.76182),
        (12.1402, 2.7, 1.497),
        (-44.9651, 2.1639, None),  # 15
        (15.6099, 2.3703, 1.6779),
        (-90.4022, 9.4325, None),
        (202.7558, 1.2, 1.755),
        (18.2864, 1.3265, None),
        (-6.5567, 2.2446, 1.8061),  # 20
        (18.3072, 4.762, 1.6516),
        (-10.9, 0.1, None),
        (-20900.0, 2.0811, 1.755),
        (-20.0, 2.0, None),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6807014B2/embodiment-4")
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
