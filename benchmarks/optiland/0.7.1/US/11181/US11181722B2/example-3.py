"""Projection zoom lens, 21 elements, 28.569 to 36.842 mm, f/2.5 to 2.633. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 30
EPD = 1.0  # no value depends on it

POSITIONS = {  # d16, d18, d23, d30, d42
    1: (11.632, 55.095, 4.982, 65.535, 2.215),
    2: (13.27, 44.271, 14.14, 52.486, 15.292),
    3: (11.074, 36.236, 23.903, 39.602, 28.643),
}


def rows(d16, d18, d23, d30, d42):
    """Surfaces 1 to 48: radius, thickness, index."""
    return [
        (147.813, 8.8, 1.72342),  # 1
        (89.173, 24.543, None),
        (184.515, 7.4, 1.72342),
        (101.258, 17.53, None),
        (149.056, 18.327, 1.834),  # 5
        (-3904.704, 0.3, None),
        (155.263, 5.4, 1.7859),
        (73.049, 23.823, None),
        (447.641, 7.0, 1.54072),
        (-1270.282, 0.3, None),  # 10
        (202.461, 4.6, 1.7552),
        (61.437, 39.467, None),
        (127.054, 17.201, 1.51633),
        (-83.052, 0.3, None),
        (-434.636, 3.8, 1.497),  # 15
        (75.639, d16, None),
        (-169.902, 3.2, 1.497),
        (146.525, d18, None),
        (INF, 15.0, None),
        (317.141, 7.0, 1.51633),  # 20
        (-129.261, 0.3, None),
        (102.604, 5.5, 1.8061),
        (442.917, d23, None),
        (-170.039, 3.2, 1.437),
        (80.443, 16.109, None),  # 25
        (-114.916, 3.2, 1.437),
        (111.289, 5.261, None),
        (111.85, 8.0, 1.53172),
        (-112.121, 10.0, None),
        (INF, d30, None),  # 30
        (106.816, 9.822, 1.497),
        (-104.548, 6.586, None),
        (-82.53, 2.8, 1.883),
        (117.091, 15.0, None),
        (184.891, 9.124, 1.497),  # 35
        (-129.222, 0.3, None),
        (174.808, 11.187, 1.437),
        (-99.817, 0.6, None),
        (259.287, 3.3, 1.883),
        (70.035, 2.357, None),  # 40
        (75.962, 9.817, 1.437),
        (INF, d42, None),
        (101.125, 8.887, 1.497),
        (-842.499, 20.0, None),
        (INF, 116.5, 1.5168),  # 45
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),
        (INF, 0.5, None),  # 48
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11181722B2/example-3")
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
