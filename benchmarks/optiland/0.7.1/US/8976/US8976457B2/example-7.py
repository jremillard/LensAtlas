"""Projection zoom lens, 17 elements, 57.394 to 42.111 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d16, d20, d41
    1: (52.067, 5.798, 2.182, 80.288, 0.516),
    2: (51.799, 43.595, 2.274, 42.667, 0.244),
    3: (51.52, 82.674, 3.14, 3.0, 0.558),
}


def rows(d9, d14, d16, d20, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (INF, 2.0, None),  # 1
        (276.445, 7.583, 1.5168),
        (-6845.564, 0.53, None),
        (155.052, 7.628, 1.58913),
        (74.688, 14.491, None),  # 5
        (518.575, 5.073, 1.497),
        (80.036, 16.586, None),
        (-164.081, 4.542, 1.497),
        (149.331, d9, None),
        (-253.939, 4.564, 1.6727),  # 10
        (157.278, 2.591, None),
        (176.848, 12.268, 1.7859),
        (-130.213, 67.889, None),
        (INF, d14, None),
        (202.486, 11.031, 1.497),  # 15
        (-101.142, d16, None),
        (-99.041, 4.08, 1.63854),
        (308.308, 1.775, None),
        (277.401, 8.072, 1.497),
        (-143.839, d20, None),  # 20
        (INF, 4.722, None),
        (-182.801, 3.107, 1.497),
        (77.18, 1.825, None),
        (74.827, 6.311, 1.8061),
        (1295.891, 66.233, None),  # 25
        (-57.116, 3.744, 1.883),
        (189.184, 2.677, None),
        (277.101, 9.229, 1.497),
        (-82.327, 0.7, None),
        (217.203, 11.569, 1.497),  # 30
        (-75.5, 0.7, None),
        (157.079, 3.898, 1.7859),
        (79.86, 3.17, None),
        (93.116, 10.443, 1.497),
        (-237.551, 0.7, None),  # 35
        (122.687, 5.586, 1.497),
        (771.052, 19.0, None),
        (INF, 116.5, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8976457B2/example-7")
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
