"""Zoom lens, 14 elements, 1 to 7.329 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.113, 3.321, 0.446, 0.446494),
    2: (2.362, 0.665, 0.853, 0.446786),
    3: (3.103, 0.261, 0.516, 0.448969),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (10.769, 0.25, 1.80518),  # 1
        (4.466, 0.94, 1.60311),
        (-14.784, 0.01, None),
        (3.874, 0.5, 1.62299),
        (12.13, d5, None),  # 5
        (13.356, 0.11, 1.834),
        (1.459, 0.45, None),
        (-1.694, 0.1, 1.6968),
        (1.913, 0.31, 1.84666),
        (-11.46, d10, None),  # 10
        (-2.419, 0.1, 1.6968),
        (-17.528, d12, None),
        (INF, 0.16, None),
        (56.713, 0.42, 1.72),
        (-2.467, 0.11, None),  # 15
        (4.226, 0.45, 1.60311),
        (-4.521, 0.09, None),
        (-2.879, 0.12, 1.84666),
        (-12.569, 0.01, None),
        (1.583, 0.59, 1.49831),  # 20
        (13.471, 1.28, None),
        (-2.218, 0.1, 1.834),
        (1.244, 0.16, None),
        (5.689, 0.32, 1.49831),
        (-1.793, 0.01, None),  # 25
        (1.545, 0.53, 1.48749),
        (-2.46, 0.48, None),
        (INF, 0.57, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4618219A/example-3")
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
