"""Zoom lens with wide-angle attachment, 22 elements, 5.597 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.28  # no value depends on it

ROWS = [  # radius, thickness, index
    (-200.0, 2.0, 1.60311),  # 1
    (162.86, 9.441, None),
    (131.918, 1.72, 1.80518),
    (55.365, 8.5, 1.64),
    (-198.061, 0.1, None),  # 5
    (43.354, 5.0, 1.64),
    (94.875, 1.038, None),
    (104.043, 0.7, 1.713),
    (19.844, 3.2, None),
    (-38.74, 0.7, 1.7725),  # 10
    (36.985, 2.3, None),
    (-101.786, 0.7, 1.72342),
    (16.543, 4.5, 1.7847),
    (-72.304, 41.535, None),
    (-27.427, 0.6, 1.7859),  # 15
    (24.284, 2.5, 1.7552),
    (-199.487, 3.424, None),
    (-319.952, 0.6, 1.69895),
    (276.454, 2.5, 1.6968),
    (-33.288, 0.1, None),  # 20
    (224.854, 1.5, 1.64),
    (-59.96, 0.7, None),
    (INF, 11.0, 1.63854),
    (INF, 5.5, None),
    (21.7, 3.15, 1.757),  # 25
    (65.65, 0.1, None),
    (11.5, 3.88, 1.713),
    (36.0, 1.59, 1.80518),
    (8.13, 6.29, None),
    (-13.8, 1.72, 1.7847),  # 30
    (49.46, 3.9, 1.6779),
    (-18.866, 1.76, None),
    (137.39, 2.36, 1.66446),
    (-31.92, 0.1, None),
    (21.42, 1.8, 1.5927),  # 35
    (1051.429, 1.2, None),
    (INF, 6.8, 1.63854),
    (INF, 8.496864, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4518227A/example-23-attachment-and-zoom-lens")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["fg1"] = focal_length(build(ROWS[0:2]))
print(json.dumps(out))
