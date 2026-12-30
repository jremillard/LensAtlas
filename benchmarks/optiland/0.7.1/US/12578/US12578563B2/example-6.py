"""Zoom lens, 21 elements, 103 to 388 mm, f/4.79 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d15, d19, d24, d31, d35, d39
    1: (1.5, 2.78743, 43.10977, 1.5, 2.78339, 2.91369, 11.77968, 30.82578),
    2: (51.41466, 21.86893, 22.5055, 7.74332, 1.5, 7.2397, 4.36491, 33.91392),
    3: (74.36616, 38.13088, 1.5, 4.48521, 13.17816, 2.04512, 10.41687, 33.05806),
}


def rows(d2, d8, d15, d19, d24, d31, d35, d39):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (125.992, 7.5, 1.48749),  # 1
        (2337.2446, d2, None),
        (56.6122, 6.7, 1.43385),
        (405.7473, 0.2, None),
        (285.7363, 1.8, 1.834),  # 5
        (45.4031, 0.4, None),
        (45.3768, 8.1, 1.43385),
        (-985.401, d8, None),
        (-121.3238, 1.3, 1.49782),
        (45.246, 3.913, None),  # 10
        (-219.1132, 1.4, 1.755),
        (41.5079, 5.122, 2.001),
        (-205.7641, 2.09, None),
        (-70.1006, 1.3, 1.72916),
        (222.9918, d15, None),  # 15
        (68.7539, 4.155, 1.497),
        (-1376.4126, 0.2, None),
        (70.828, 4.774, 1.497),
        (-198.7875, d19, None),
        (50.2645, 3.67, 1.49782),  # 20
        (159.3159, 2.838, None),
        (-111.4927, 1.4, 1.48749),
        (-1001.6428, 3.0, None),
        (INF, d24, None),
        (118.9159, 1.3, 2.00069),  # 25
        (39.7302, 2.777, None),
        (59.189, 6.75, 1.603),
        (-33.1056, 1.2, 1.834),
        (-79.3818, 1.0, None),
        (48.9629, 3.035, 1.738),  # 30
        (135.6871, d31, None),
        (144.8538, 3.713, 1.738),
        (-56.0133, 1.018, None),
        (-54.2284, 1.1, 1.7725),
        (40.7236, d35, None),  # 35
        (-78.3572, 2.539, 1.68893),
        (-49.2437, 10.535, None),
        (-37.591, 1.1, 1.76385),
        (-159.9882, d39, None),
        (121.2724, 4.09, 1.60342),  # 40
        (-528.7246, 32.801, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12578563B2/example-6")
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
