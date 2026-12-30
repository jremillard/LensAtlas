"""Zoom lens, 10 elements, 28.8 to 67.2 mm, f/4.05 to 6.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d20
    1: (21.12, 18.898819),
    2: (8.32, 30.623912),
    3: (1.92, 44.303767),
}


def rows(d6, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (99.2669, 1.408, 1.79668),  # 1
        (17.6485, 3.84, None),
        (60.8589, 1.28, 1.84042),
        (32.2218, 1.92, None),
        (23.5811, 3.84, 1.7552),  # 5
        (64.192, d6, None),
        (19.8011, 2.816, 1.62041),
        (-435.6789, 3.84, None),
        (INF, 1.28, None),
        (14.9697, 3.456, 1.53996),  # 10
        (-23.1114, 1.024, 1.86074),
        (1830.0156, 0.64, None),
        (-40.4057, 1.92, 1.84042),
        (13.8199, 0.64, None),
        (17.2987, 3.2, 1.65128),  # 15
        (-17.7363, 5.76, None),
        (-9.9014, 2.304, 1.744),
        (-9.8358, 3.84, None),
        (-9.8645, 1.536, 1.7481),
        (-21.6676, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5737129A/embodiment-3")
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
