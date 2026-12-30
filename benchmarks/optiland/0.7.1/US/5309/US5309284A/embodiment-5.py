"""Zoom lens, 16 elements, 82 to 196 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d19, d29
    1: (3.4861, 24.3188, 18.2359, 53.02325),
    2: (40.0663, 1.6965, 4.2779, 53.02364),
}


def rows(d7, d14, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (125.391, 9.0, 1.49782),  # 1
        (-472.38, 11.8758, None),
        (71.307, 3.3, 1.80458),
        (54.092, 11.7, 1.49782),
        (481.016, 1.8529, None),  # 5
        (1070.937, 3.4, 1.54814),
        (170.132, d7, None),
        (-263.017, 2.0, 1.62041),
        (39.683, 4.3, None),
        (-146.617, 2.0, 1.53996),  # 10
        (36.456, 5.6, 1.80458),
        (471.68, 2.4, None),
        (-62.547, 2.7, 1.6935),
        (427.03, d14, None),
        (185.077, 5.0, 1.51835),  # 15
        (-75.07, 0.2, None),
        (254.444, 7.0, 1.56384),
        (-42.868, 2.3, 1.75692),
        (-169.008, d19, None),
        (32.814, 7.0, 1.49782),  # 20
        (286.137, 0.2, None),
        (39.757, 5.0, 1.5168),
        (120.996, 1.0, None),
        (381.229, 3.0, 1.80384),
        (35.741, 19.22, None),  # 25
        (77.382, 5.5, 1.64831),
        (-65.426, 5.26, None),
        (-30.402, 3.0, 1.79668),
        (-66.961, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5309284A/embodiment-5")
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
print(json.dumps(out))
