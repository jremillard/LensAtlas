"""Zoom lens, 10 elements, 28.8 to 67.2 mm, f/3.83 to 6.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d20
    1: (20.9642, 19.281893),
    2: (8.1413, 30.371463),
    3: (1.92, 42.922315),
}


def rows(d6, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (53.7484, 1.408, 1.79668),  # 1
        (21.3921, 2.816, None),
        (42.9528, 1.28, 1.84042),
        (19.0318, 2.944, None),
        (20.3672, 3.84, 1.7552),  # 5
        (41.8325, d6, None),
        (20.2612, 2.816, 1.62041),
        (232.5769, 1.92, None),
        (14.6217, 3.456, 1.53996),
        (-26.3263, 1.024, 1.86074),  # 10
        (-132.1234, 0.64, None),
        (-49.4641, 2.56, 1.84042),
        (15.3902, 0.64, None),
        (22.5125, 2.56, 1.66755),
        (-23.0999, 0.64, None),  # 15
        (INF, 4.48, None),
        (-16.3562, 2.304, 1.79631),
        (-14.0394, 4.48, None),
        (-9.9751, 1.536, 1.6968),
        (-25.4471, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5737129A/embodiment-4")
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
