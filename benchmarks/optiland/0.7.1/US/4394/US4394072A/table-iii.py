"""Zoom lens, 10 elements, 79.977 to 199.775 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d7, d10, d17
    1: (2.538, 17.66, 33.546, 73.46),
    2: (31.108, 4.0, 18.635, 73.46),
    3: (43.929, 8.315, 1.5, 73.46),
}


def rows(d5, d7, d10, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (71.898, 3.5, 1.785),  # 1
        (47.938, 8.0, 1.517),
        (-472.407, 0.35, None),
        (128.7, 4.0, 1.517),
        (198.079, d5, None),  # 5
        (-176.961, 1.5, 1.517),
        (82.431, d7, None),
        (-91.809, 1.5, 1.72),
        (22.717, 4.0, 1.762),
        (83.346, d10, None),  # 10
        (30.913, 8.0, 1.531),
        (-23.367, 1.5, 1.785),
        (-116.769, 12.859, None),
        (142.709, 5.446, 1.785),
        (-41.534, 9.466, None),  # 15
        (-22.573, 1.5, 1.785),
        (-76.322, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4394072A/table-iii")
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
