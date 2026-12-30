"""Telephoto lens, 19 elements, 292.5 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (125.14, 6.663, 1.53775),  # 1
    (1851.356, 0.15, None),
    (59.805, 10.676, 1.437001),
    (262.678, 28.838, None),
    (46.054, 7.325, 1.437001),  # 5
    (4710.018, 1.6, 1.90265),
    (30.903, 1.232, None),
    (31.124, 7.235, 1.437001),
    (211.923, 4.436, None),
    (64.379, 5.654, 1.66382),  # 10
    (-76.867, 1.3, 1.654115),
    (84.138, 4.271, None),
    (INF, 4.0, None),
    (898.004, 1.1, 1.496997),
    (37.914, 20.506, None),  # 15
    (-122.862, 2.483, 1.48749),
    (-51.275, 1.5, None),
    (212.753, 3.3, 1.62004),
    (-38.078, 1.1, 1.59319),
    (42.404, 1.65, None),  # 20
    (-1123.057, 1.1, 1.59349),
    (48.084, 1.5, None),
    (36.98, 7.966, 1.61266),
    (-28.819, 1.3, 1.59319),
    (237.49, 2.0, None),  # 25
    (60.518, 1.3, 1.92286),
    (21.378, 7.261, 1.720467),
    (-1990.403, 5.379, None),
    (-44.86, 1.3, 1.816),
    (36.494, 4.671, 1.737999),  # 30
    (197.557, 0.5, None),
    (53.113, 5.7, 1.58144),
    (-118.041, 35.637356, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372741B2/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
