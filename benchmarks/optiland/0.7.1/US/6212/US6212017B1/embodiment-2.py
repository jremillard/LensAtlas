"""Zoom lens, 15 elements, 36.12 to 101.89 mm, f/3.1 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d16, d29
    1: (0.99, 20.81, 5.65, 38.353834),
    2: (17.38, 8.44, 1.18, 46.733646),
    3: (25.64, 1.0, 0.8, 49.072111),
}


def rows(d5, d13, d16, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (103.692, 2.5, 1.80518),  # 1
        (48.02, 8.8, 1.6968),
        (206.063, 0.1, None),
        (55.454, 5.9, 1.757),
        (256.388, d5, None),  # 5
        (207.783, 1.7, 1.83481),
        (25.867, 0.54, None),
        (26.913, 1.5, 1.7725),
        (18.155, 8.08, None),
        (-43.965, 1.3, 1.72916),  # 10
        (50.721, 0.15, None),
        (36.336, 3.4, 1.80518),
        (-161.141, d13, None),
        (INF, 1.5, None),
        (54.706, 2.7, 1.6968),  # 15
        (2926.617, d16, None),
        (23.722, 4.47, 1.8061),
        (-166.959, 1.82, None),
        (-59.918, 1.35, 1.80518),
        (35.127, 4.65, None),  # 20
        (43.126, 1.25, 1.8061),
        (20.277, 4.07, 1.48749),
        (-249.542, 6.13, None),
        (-231.317, 4.39, 1.6223),
        (-23.389, 3.8, None),  # 25
        (-16.846, 1.5, 1.83481),
        (-43.553, 0.1, None),
        (128.272, 3.5, 1.65844),
        (-84.587, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6212017B1/embodiment-2")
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
