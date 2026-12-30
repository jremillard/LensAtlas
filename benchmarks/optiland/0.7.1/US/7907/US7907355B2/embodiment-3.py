"""Zoom lens, 26 elements, 8.5 to 119 mm, f/2 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 36
EPD = 0.43  # no value depends on it

POSITIONS = {  # d22, d32, d35, d55
    1: (0.74, 47.0, 6.87, 7.533595),
    2: (32.18, 11.04, 11.39, 7.519956),
    3: (46.57, 6.97, 1.07, 7.498575),
}


def rows(d22, d32, d35, d55):
    """Surfaces 1 to 55: radius, thickness, index."""
    return [
        (350.757, 2.15, 1.58913),  # 1
        (40.598, 16.6, None),
        (-82.36, 1.85, 1.58913),
        (199.428, 0.15, None),
        (80.645, 4.62, 1.92286),  # 5
        (182.066, 5.15, None),
        (-459.835, 6.17, 1.58144),
        (-78.171, 8.39, None),
        (INF, 2.5, 1.51633),
        (INF, 5.8, 1.4165),  # 10
        (INF, 2.5, 1.51633),
        (INF, 4.5, None),
        (21209.039, 7.16, 1.497),
        (-61.436, 1.6, 1.72047),
        (-111.094, 0.2, None),  # 15
        (557.031, 1.6, 1.71736),
        (50.14, 9.71, 1.497),
        (-212.859, 0.2, None),
        (66.094, 8.39, 1.497),
        (-202.02, 0.2, None),  # 20
        (73.707, 4.3, 1.6968),
        (235.694, d22, None),
        (33.153, 1.0, 1.83481),
        (14.823, 4.28, None),
        (-62.166, 0.75, 1.83481),  # 25
        (34.636, 0.24, None),
        (20.894, 4.45, 1.78472),
        (-52.654, 0.92, None),
        (-25.006, 0.75, 1.883),
        (37.057, 1.02, None),  # 30
        (41.002, 1.68, 1.78472),
        (236.457, d32, None),
        (-29.356, 0.75, 1.757),
        (41.901, 3.0, 1.84666),
        (-4590.352, d35, None),  # 35
        (INF, 2.0, None),
        (331.25, 4.68, 1.67003),
        (-54.688, 0.2, None),
        (188.726, 5.84, 1.53172),
        (-47.948, 0.2, None),  # 40
        (78.561, 9.07, 1.50127),
        (-31.884, 1.4, 2.0033),
        (287.046, 0.47, None),
        (41.291, 6.35, 1.6485),
        (-280.296, 20.29, None),  # 45
        (30.205, 4.88, 1.48749),
        (926.124, 1.2, 1.883),
        (23.826, 6.18, None),
        (84.732, 3.61, 1.5927),
        (-99.572, 5.63, None),  # 50
        (40.366, 4.15, 1.50127),
        (-335.242, 5.0, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),
        (INF, d55, None),  # 55
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7907355B2/embodiment-3")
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
# From surface 52, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[51:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 52, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[51:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 52, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[51:-1])
print(json.dumps(out))
