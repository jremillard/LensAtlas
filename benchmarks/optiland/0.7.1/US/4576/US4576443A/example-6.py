"""Zoom lens, 15 elements, 36.1 to 102 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d15, d28
    1: (1.15, 16.97, 11.72, 37.85),
    2: (18.94, 6.75, 4.15, 45.4707),
    3: (27.41, 0.38, 2.04, 47.52),
}


def rows(d5, d13, d15, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (111.76, 2.5, 1.80518),  # 1
        (48.983, 8.7, 1.6968),
        (294.907, 0.1, None),
        (57.789, 5.9, 1.757),
        (260.0, d5, None),  # 5
        (560.804, 1.7, 1.83481),
        (26.766, 2.0, None),
        (43.0, 1.5, 1.7725),
        (20.455, 4.8, None),
        (-42.52, 1.3, 1.72916),  # 10
        (70.68, 0.26, None),
        (39.396, 3.6, 1.80518),
        (-112.693, d13, None),
        (54.532, 2.7, 1.6968),
        (-345.6, d15, None),  # 15
        (22.834, 4.3, 1.8061),
        (148.331, 2.2, None),
        (-63.45, 1.35, 1.80518),
        (41.189, 2.63, None),
        (39.802, 1.25, 1.8061),  # 20
        (19.725, 5.9, 1.48749),
        (-54.727, 5.28, None),
        (-84.612, 4.3, 1.6223),
        (-23.667, 5.17, None),
        (-16.432, 1.5, 1.83481),  # 25
        (-36.49, 0.1, None),
        (128.792, 3.8, 1.65844),
        (-86.681, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4576443A/example-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
