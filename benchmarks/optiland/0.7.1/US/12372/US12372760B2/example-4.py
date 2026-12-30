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

POSITIONS = {  # d12, d22, d26, d32, d45
    1: (18.577, 24.786, 4.441, 23.594, 6.067),
    2: (23.293, 11.372, 16.088, 12.373, 14.339),
    3: (19.958, 5.06, 25.528, 4.219, 22.699),
}


def rows(d12, d22, d26, d32, d45):
    """Surfaces 1 to 51: radius, thickness, index."""
    return [
        (112.89, 6.5, 1.62299),  # 1
        (63.068, 18.977, None),
        (120.349, 5.2, 1.72916),
        (59.947, 20.429, None),
        (209.639, 4.3, 1.59282),  # 5
        (69.702, 16.703, None),
        (1517.502, 13.003, 1.58144),
        (-97.91, 23.938, None),
        (1045.425, 14.198, 1.5168),
        (-74.463, 0.3, None),  # 10
        (-5265.796, 3.0, 1.72916),
        (52.869, d12, None),
        (-1627.519, 2.5, 1.497),
        (160.916, 2.98, None),
        (49.859, 11.345, 1.5168),  # 15
        (-83.131, 1.97, None),
        (-120.761, 2.1, 1.8061),
        (46.905, 7.943, None),
        (-143.608, 2.2, 1.59282),
        (174.189, 2.341, None),  # 20
        (99.143, 6.745, 1.58144),
        (-193.655, d22, None),
        (85687.816, 6.749, 1.54072),
        (-81.222, 13.905, None),
        (69.67, 6.045, 1.7433),  # 25
        (-5194.753, d26, None),
        (-84.762, 1.8, 1.437),
        (36.165, 9.563, None),
        (-71.338, 1.6, 1.437),
        (74.847, 1.504, None),  # 30
        (57.51, 5.556, 1.56732),
        (-75.992, d32, None),
        (INF, 23.945, None),
        (-51.907, 5.167, 1.437),
        (-28.243, 2.819, None),  # 35
        (-25.918, 1.8, 1.8042),
        (-55.299, 1.33, None),
        (-239.255, 5.388, 1.437),
        (-51.034, 1.122, None),
        (92.414, 8.406, 1.437),  # 40
        (-54.526, 1.201, None),
        (-483.006, 2.0, 1.8061),
        (43.678, 3.337, None),
        (51.078, 8.814, 1.437),
        (-81.064, d45, None),  # 45
        (102.319, 5.813, 1.61997),
        (-193.965, 13.5, None),
        (INF, 70.0, 1.5168),
        (INF, 4.0, None),
        (INF, 3.0, 1.48749),  # 50
        (INF, 1.5, None),  # 51
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372760B2/example-4")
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
