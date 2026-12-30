"""Zoom lens, 13 elements, 44.3 to 84 mm, f/2.4. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19, d25
    1: (40.06, 5.582, 10.093, 42.584801),
    2: (15.127, 10.326, 5.348, 48.613434),
    3: (1.2, 14.374, 1.3, 56.445115),
}


def rows(d6, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (158.797, 1.5, 1.72916),  # 1
        (43.584, 7.719, None),
        (-163.991, 1.5, 1.618),
        (100.064, 0.2, None),
        (65.845, 4.788, 1.80518),  # 5
        (249.616, d6, None),
        (76.435, 6.716, 1.618),
        (-95.545, 0.15, None),
        (50.707, 9.247, 1.48749),
        (-63.083, 1.649, 1.80518),  # 10
        (127.349, 0.873, None),
        (52.92, 6.0, 1.7725),
        (176.499, d13, None),
        (INF, 2.434, None),
        (-91.988, 4.0, 1.80518),  # 15
        (-41.856, 1.3, 1.48749),
        (33.484, 4.647, None),
        (-41.018, 1.3, 1.48749),
        (-620.888, d19, None),
        (142.111, 4.196, 1.72916),  # 20
        (-48.562, 0.15, None),
        (133.143, 4.437, 1.72916),
        (-53.566, 1.374, None),
        (-38.019, 1.5, 1.80518),
        (-157.708, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317271B1/embodiment-6")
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
