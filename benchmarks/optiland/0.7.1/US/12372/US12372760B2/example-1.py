"""Zoom projection lens, 23 elements, 13.115 to 19.127 mm, f/2.35 to 2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 33
EPD = 0.66  # no value depends on it

POSITIONS = {  # d14, d22, d26, d32, d45
    1: (30.335, 20.934, 4.751, 33.084, 6.0),
    2: (32.948, 9.092, 16.737, 21.15, 15.177),
    3: (29.249, 3.356, 27.004, 12.014, 23.48),
}


def rows(d14, d22, d26, d32, d45):
    """Surfaces 1 to 51: radius, thickness, index."""
    return [
        (106.581, 6.5, 1.62299),  # 1
        (63.433, 16.118, None),
        (97.699, 5.2, 1.72916),
        (51.928, 24.53, None),
        (242.462, 4.3, 1.59282),  # 5
        (66.885, 15.796, None),
        (248.848, 15.788, 1.58144),
        (-99.187, 6.3, None),
        (191.181, 4.123, 1.6727),
        (60.687, 5.886, None),  # 10
        (70.334, 25.21, 1.5168),
        (-67.549, 0.3, None),
        (-524.049, 3.0, 1.72916),
        (54.291, d14, None),
        (989.335, 7.519, 1.5168),  # 15
        (-51.381, 1.857, None),
        (-62.834, 2.1, 1.8061),
        (110.132, 5.877, None),
        (-103.401, 2.246, 1.59282),
        (101.746, 2.708, None),  # 20
        (117.78, 7.555, 1.58144),
        (-84.602, d22, None),
        (-390.397, 5.542, 1.54072),
        (-74.782, 0.769, None),
        (59.464, 6.259, 1.7433),  # 25
        (343.396, d26, None),
        (-91.179, 1.8, 1.437),
        (34.024, 9.878, None),
        (-71.362, 1.604, 1.437),
        (83.948, 1.294, None),  # 30
        (56.653, 5.688, 1.56732),
        (-72.825, d32, None),
        (INF, 23.8, None),
        (-43.788, 6.025, 1.437),
        (-26.929, 2.765, None),  # 35
        (-24.924, 1.8, 1.8042),
        (-49.585, 0.858, None),
        (-351.166, 5.757, 1.437),
        (-48.772, 1.462, None),
        (129.382, 8.077, 1.437),  # 40
        (-52.148, 1.374, None),
        (-259.563, 2.0, 1.8061),
        (47.611, 2.645, None),
        (54.167, 8.694, 1.437),
        (-76.885, d45, None),  # 45
        (81.437, 5.892, 1.61997),
        (-333.642, 13.5, None),
        (INF, 70.0, 1.5168),
        (INF, 4.0, None),
        (INF, 3.0, 1.48749),  # 50
        (INF, 1.5, None),  # 51
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372760B2/example-1")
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
# From surface 47, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[46:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 47, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[46:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 47, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[46:-1])
print(json.dumps(out))
