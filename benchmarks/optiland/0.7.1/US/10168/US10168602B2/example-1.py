"""Projection zoom lens, 20 elements, 26.325 to 39.235 mm, f/2.326 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d18, d20, d25, d37
    1: (23.292, 34.246, 3.787, 28.534, 2.0),
    2: (23.797, 14.926, 22.602, 14.813, 15.721),
    3: (15.124, 7.512, 38.69, 2.179, 28.355),
}


def rows(d14, d18, d20, d25, d37):
    """Surfaces 1 to 45: radius, thickness, index."""
    return [
        (137.394, 3.8, 1.63854),  # 1
        (42.278, 10.276, None),
        (-273.408, 2.5, 1.497),
        (61.727, 10.245, None),
        (-84.659, 3.4, 1.497),  # 5
        (140.604, 0.727, None),
        (65.491, 13.296, 1.54072),
        (-59.009, 4.147, None),
        (-50.544, 3.5, 1.56883),
        (-144.955, 6.434, None),  # 10
        (-197.517, 3.6, 1.7552),
        (89.365, 3.45, None),
        (133.162, 9.921, 1.83481),
        (-100.099, d14, None),
        (-205.639, 3.8, 1.58144),  # 15
        (79.55, 3.759, None),
        (115.198, 7.086, 1.90366),
        (2630.402, d18, None),
        (82.718, 9.179, 1.59282),
        (-297.238, d20, None),  # 20
        (-114.936, 2.1, 1.437),
        (126.698, 3.9, None),
        (1461.48, 4.186, 1.6727),
        (-176.075, 3.0, None),
        (INF, d25, None),  # 25
        (102.856, 7.777, 1.437),
        (-79.801, 3.669, None),
        (-73.068, 2.4, 1.7859),
        (65.569, 3.596, None),
        (67.351, 12.291, 1.437),  # 30
        (-68.055, 0.3, None),
        (37.161, 15.685, 1.437),
        (-142.175, 13.086, None),
        (-56.284, 2.2, 1.6968),
        (37.053, 4.979, None),  # 35
        (51.917, 8.761, 1.497),
        (-153.91, d37, None),
        (89.286, 6.663, 1.497),
        (INF, 0.388, None),
        (93.824, 6.452, 1.59282),  # 40
        (INF, 20.337, None),
        (INF, 25.4, 1.5168),
        (INF, 2.0, None),
        (INF, 3.0, 1.48749),
        (INF, 0.483, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10168602B2/example-1")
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
