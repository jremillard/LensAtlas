"""Zoom lens, 22 elements, 103 to 388.02 mm, f/4.62 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d19, d20, d25, d32, d36, d40
    1: (1.5, 46.593, 15.159, 4.0, 5.383, 14.372, 11.484, 47.901939),
    2: (55.612, 31.949, 26.204, 4.086, 1.988, 8.72, 8.052, 63.775387),
    3: (81.759, 1.5, 30.746, 20.914, 1.988, 1.5, 1.477, 86.811599),
}


def rows(d6, d14, d19, d20, d25, d32, d36, d40):
    """Surfaces 1 to 40: radius, thickness, index."""
    return [
        (117.0819, 6.148, 1.59349),  # 1
        (365.5294, 0.1, None),
        (150.4892, 2.7, 1.65412),
        (74.8985, 0.184, None),
        (75.551, 10.418, 1.43385),  # 5
        (62240.162, d6, None),
        (203.4913, 2.481, 1.75575),
        (-283.1835, 1.4, 1.801),
        (143.1063, 3.532, None),
        (-181.9974, 1.4, 1.741),  # 10
        (45.8632, 3.064, 1.95),
        (92.4439, 2.411, None),
        (176.394, 1.4, 1.755),
        (113.778, d14, None),
        (115.0409, 4.065, 1.49782),  # 15
        (-112.5159, 0.1, None),
        (68.2845, 5.556, 1.5168),
        (-108.3363, 1.4, 1.90265),
        (421.1558, d19, None),
        (INF, d20, None),  # 20
        (-41.5981, 1.4, 1.94594),
        (-50.566, 0.1, None),
        (-76.3622, 1.3, 1.58144),
        (30.1854, 4.41, 1.74077),
        (1070.2033, d25, None),  # 25
        (-224.0073, 2.866, 1.95),
        (-48.5843, 0.1, None),
        (74.2943, 5.215, 1.48749),
        (-32.154, 1.3, 1.84666),
        (-425.6638, 0.1, None),  # 30
        (57.3899, 1.986, 1.801),
        (101.998, d32, None),
        (57.3583, 1.3, 1.90265),
        (27.5241, 3.049, None),
        (-196.2416, 2.311, 1.71736),  # 35
        (-51.3377, d36, None),
        (-57.0496, 1.3, 1.741),
        (50.2631, 0.1, None),
        (40.9983, 3.145, 1.74077),
        (303.4325, d40, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12164092B2/example-2")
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
