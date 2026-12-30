"""Zoom lens, 15 elements, 101.47 to 293.81 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14, d25
    1: (3.6893, 36.2034, 12.1346, 84.75525),
    2: (37.1073, 23.5608, 4.9682, 87.858677),
    3: (57.5893, 3.6916, 12.6964, 89.759164),
}


def rows(d6, d11, d14, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (143.204, 3.0, 1.80518),  # 1
        (86.643, 0.11, None),
        (86.669, 7.4, 1.48749),
        (-974.788, 0.2, None),
        (106.094, 5.0, 1.48749),  # 5
        (-1276.995, d6, None),
        (-264.62, 1.5, 1.6968),
        (54.277, 4.41, None),
        (-54.962, 1.5, 1.6968),
        (54.848, 3.6, 1.84666),  # 10
        (-2218.045, d11, None),
        (108.21, 7.13, 1.52301),
        (-31.252, 2.4, 1.80518),
        (-56.89, d14, None),
        (24.943, 8.5, 1.60311),  # 15
        (-258.779, 1.5, 1.7725),
        (88.017, 1.2, None),
        (39.231, 2.1, 1.834),
        (15.533, 6.8, 1.6172),
        (42.791, 5.87, None),  # 20
        (160.177, 3.5, 1.59551),
        (-41.022, 3.13, None),
        (-23.061, 1.0, 1.816),
        (24.016, 5.0, 1.5927),
        (-59.675, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659189A/example-4")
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
