"""Projection lens, 18 elements, 10 to 15.16 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.5  # no value depends on it

POSITIONS = {  # d11, d13, d15, d21, d39
    1: (20.2354, 2.4923, 22.6972, 1.2114, 5.9e-05),
    2: (11.3766, 4.522, 18.0744, 12.6634, -0.008258),
    3: (1.8835, 6.8056, 14.2808, 23.6666, -0.020883),
}


def rows(d11, d13, d15, d21, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (42.5017, 4.2988, 1.51633),  # 1
        (187.0723, 0.1514, None),
        (32.2705, 1.272, 1.713),
        (18.2209, 4.4855, None),
        (87.7631, 1.1508, 1.618),  # 5
        (22.7541, 3.2552, None),
        (-1364.2849, 0.9691, 1.80518),
        (32.888, 4.8142, None),
        (-43.8508, 1.1508, 1.62299),
        (41.3549, 4.2464, 1.7859),  # 10
        (-36.7718, d11, None),
        (-41.2529, 0.9389, 1.497),
        (36.1369, d13, None),
        (4148.8695, 2.0172, 1.56732),
        (-37.4794, d15, None),  # 15
        (44.8317, 3.5723, 1.48749),
        (-40.0222, 0.1514, None),
        (-82.5462, 1.0206, 1.64769),
        (27.8924, 0.1514, None),
        (29.9056, 3.4766, 1.63854),  # 20
        (-96.4925, d21, None),
        (-131.4182, 0.7571, 1.618),
        (23.6253, 1.2899, None),
        (INF, 1.5969, None),
        (28.3701, 2.2272, 1.71736),  # 25
        (-119.3088, 22.2961, None),
        (28.769, 0.7571, 1.8061),
        (19.4916, 0.89, None),
        (36.2914, 3.2853, 1.497),
        (-25.3192, 1.6682, None),  # 30
        (-18.613, 0.7571, 1.834),
        (32.7187, 0.1514, None),
        (37.2398, 3.6659, 1.497),
        (-26.7447, 0.3029, None),
        (36.8106, 4.6967, 1.497),  # 35
        (-21.8, 6.4799, None),
        (INF, 35.2824, 1.51633),
        (INF, 0.9086, 1.50847),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8976454B2/example-5")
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
