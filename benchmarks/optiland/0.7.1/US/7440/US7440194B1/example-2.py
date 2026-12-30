"""Projection zoom lens, 12 elements in five groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d21, d29
    1: (13.702, 15.406, 0.21, 0.2, 1.0),
    2: (7.957, 13.641, 3.281, 3.446, 1.0),
}


def rows(d6, d10, d14, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (82.072, 4.916, 1.7023),  # 1
        (-1344.621, 0.17, None),
        (63.239, 1.8, 1.5131),
        (22.918, 8.968, None),
        (-64.557, 1.8, 1.6315),  # 5
        (32.077, d6, None),
        (-153.501, 7.0, 1.6807),
        (-49.356, 0.17, None),
        (40.843, 4.391, 1.7306),
        (-446.649, d10, None),  # 10
        (INF, 0.618, None),
        (35.173, 3.468, 1.5379),
        (-25.518, 1.835, 1.5736),
        (-51.491, d14, None),
        (387.75, 1.726, 1.785),  # 15
        (23.589, 5.266, None),
        (-13.857, 1.846, 1.7526),
        (59.027, 7.288, 1.5802),
        (-18.948, 0.17, None),
        (196.349, 5.027, 1.7443),  # 20
        (-41.835, d21, None),
        (41.332, 5.263, 1.7427),
        (-470.461, 4.188, None),
        (INF, 23.0, 1.5168),
        (INF, 4.0, None),  # 25
        (INF, 0.5, 1.523014),
        (INF, 1.0, None),
        (INF, 2.2, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440194B1/example-2")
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
