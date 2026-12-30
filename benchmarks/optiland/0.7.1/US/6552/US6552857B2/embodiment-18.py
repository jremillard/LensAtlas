"""Zoom lens, 8 elements, 85 to 80.54 mm, f/2.9 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (11.61, 14.09, 2.1, 38.981687),
    2: (11.61, 1.0, 3.78, 50.408879),
    3: (2.89, 16.8, 2.1, 38.975048),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (61.341, 6.0, 1.618),  # 1
        (-2681.074, 0.07, None),
        (43.585, 4.18, 1.618),
        (125.938, 3.07, None),
        (-1567.212, 1.4, 1.67722),  # 5
        (50.625, d6, None),
        (INF, 3.18, None),
        (-33.811, 1.03, 1.54141),
        (46.885, 2.75, None),
        (-62.036, 2.06, 1.7725),  # 10
        (-37.69, 0.07, None),
        (51.724, 6.26, 1.5924),
        (-42.63, d13, None),
        (-120.794, 4.89, 1.7725),
        (-31.503, d15, None),  # 15
        (-27.51, 1.17, 1.66672),
        (1066.2, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-18")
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
