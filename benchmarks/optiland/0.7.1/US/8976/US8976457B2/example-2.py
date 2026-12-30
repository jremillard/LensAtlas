"""Projection zoom lens, 16 elements, 65.55 to 45.259 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d12, d16, d18, d39
    1: (51.318, 14.167, 1.89, 92.317, 0.758),
    2: (53.698, 58.157, 1.344, 46.493, 0.237),
    3: (56.307, 97.604, 2.996, 2.785, 0.519),
}


def rows(d9, d12, d16, d18, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (INF, 1.0, None),  # 1
        (149.558, 14.852, 1.5168),
        (-2194.282, 0.5, None),
        (152.354, 4.762, 1.497),
        (64.218, 21.999, None),  # 5
        (-209.441, 3.842, 1.62004),
        (104.134, 10.154, None),
        (-419.775, 3.897, 1.497),
        (159.415, d9, None),
        (-756.258, 7.22, 1.713),  # 10
        (-129.383, 52.151, None),
        (INF, d12, None),
        (-81.909, 4.579, 1.54814),
        (224.956, 4.771, None),
        (811.919, 8.22, 1.5168),  # 15
        (-115.062, d16, None),
        (205.757, 11.616, 1.497),
        (-112.302, d18, None),
        (INF, 3.197, None),
        (-399.356, 2.785, 1.497),  # 20
        (80.789, 2.154, None),
        (78.34, 7.168, 1.72342),
        (12223.445, 67.512, None),
        (-58.611, 3.599, 1.8061),
        (145.556, 3.332, None),  # 25
        (269.41, 10.615, 1.497),
        (-87.095, 0.2, None),
        (171.007, 12.423, 1.497),
        (-72.593, 0.2, None),
        (313.576, 3.86, 1.8061),  # 30
        (76.778, 2.881, None),
        (85.598, 8.864, 1.497),
        (-646.546, 0.2, None),
        (95.041, 6.942, 1.497),
        (1388.368, 19.318, None),  # 35
        (INF, 116.5, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8976457B2/example-2")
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
