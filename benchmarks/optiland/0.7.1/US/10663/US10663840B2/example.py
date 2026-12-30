"""Projection lens for a three-chip mirror projector, 40 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (200.548, 8.998, 1.5168),  # 1
    (-339.167, 0.44, None),
    (144.309, 4.397, 1.58913),
    (63.164, 9.887, None),
    (338.864, 3.517, 1.497),  # 5
    (83.834, 13.026, None),
    (-71.547, 3.517, 1.6727),
    (217.426, 13.262, None),
    (320.664, 8.512, 1.5168),
    (-84.918, 33.543, None),  # 10
    (-465.975, 6.155, 1.72342),
    (-124.991, 0.44, None),
    (70.81, 7.314, 1.63854),
    (INF, 4.246, None),
    (-111.617, 2.638, 1.497),  # 15
    (72.389, 4.07, None),
    (197.279, 2.198, 1.497),
    (56.031, 6.964, None),
    (-66.585, 2.198, 1.497),
    (4279.727, 22.746, None),  # 20
    (234.753, 6.155, 1.68893),
    (-113.689, 0.44, None),
    (INF, 51.874, None),
    (-225.015, 7.195, 1.497),
    (-45.823, 3.23, None),  # 25
    (-42.827, 2.638, 1.7859),
    (INF, 0.925, None),
    (249.857, 8.839, 1.497),
    (-68.63, 0.44, None),
    (130.099, 8.062, 1.497),  # 30
    (-137.475, 21.003, None),
    (-1674.608, 3.517, 1.7859),
    (63.477, 3.208, None),
    (72.886, 9.565, 1.497),
    (-186.634, 3.48, None),  # 35
    (138.054, 5.116, 1.497),
    (INF, 0.44, None),
    (152.648, 4.779, 1.497),
    (INF, 9.552, None),
    (INF, 17.0, 1.5168),  # 40
    (INF, 0.01, None),
    (INF, 17.0, 1.5168),
    (INF, 1.0, None),
    (INF, 71.0, 1.5168),
    (INF, 4.397, None),  # 45
    (INF, 2.638, 1.50847),
    (INF, 0.519, None),  # 47
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10663840B2/example")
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
out["image"] = focus(lens)
print(json.dumps(out))
