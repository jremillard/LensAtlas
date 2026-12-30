"""Lens with several focus positions, 8 elements, 85.29 to 84.98 mm, f/2.9. Optiland 0.7.1.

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
    1: (7.67, 16.69, 1.91, 39.006957),
    2: (7.67, 4.3, 3.57, 49.727561),
    3: (1.53, 16.69, 1.91, 39.016473),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (61.471, 6.85, 1.5924),  # 1
        (-199.032, 0.64, None),
        (45.274, 5.0, 1.497),
        (74.061, 6.26, None),
        (-54.503, 2.2, 1.62588),  # 5
        (60.762, d6, None),
        (INF, 1.57, None),
        (-391.546, 1.0, 1.53172),
        (69.575, 3.11, None),
        (-43.41, 2.92, 1.7725),  # 10
        (-32.903, 0.1, None),
        (52.896, 4.63, 1.5924),
        (-71.126, d13, None),
        (-129.102, 4.22, 1.7725),
        (-31.271, d15, None),  # 15
        (-27.022, 1.7, 1.67003),
        (619.349, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-16")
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
