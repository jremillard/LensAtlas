"""Zoom lens, 10 elements, 100 to 200 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d9, d19
    1: (99.8316, 121.182743),
    2: (42.9479, 148.647626),
    3: (2.7253, 187.498874),
}


def rows(d9, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (206.703, 18.6, 1.62041),  # 1
        (769.754, 6.3, None),
        (671.617, 10.6, 1.80454),
        (-971.891, 4.3, 1.67003),
        (65.723, 19.4, None),  # 5
        (6124.694, 4.3, 1.62041),
        (205.649, 15.7, None),
        (96.714, 8.6, 1.80518),
        (141.027, d9, None),
        (311.7, 7.1, 1.6968),  # 10
        (-394.694, 0.3, None),
        (83.54, 9.4, 1.62041),
        (216.683, 0.3, None),
        (61.466, 9.7, 1.60311),
        (110.186, 11.1, None),  # 15
        (540.08, 8.9, 1.80518),
        (51.494, 16.0, None),
        (258.971, 8.9, 1.70154),
        (-137.347, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4169660A/embodiment-2")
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
