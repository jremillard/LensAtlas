"""Endoscope objective with an image inside, 13 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.0999113  # from F/10, not given

ROWS = [  # radius, thickness, index
    (INF, 0.5, 2.001),  # 1
    (INF, 0.15, None),
    (INF, 0.373, 1.95375),
    (-0.558, 0.102, None),
    (-0.384, 0.284, 1.80518),  # 5
    (-0.638, 0.283, None),
    (6.354, 0.48, 1.7725),
    (-1.359, 0.835, None),
    (3.334, 1.103, 1.80518),
    (-3.062, 0.064, None),  # 10
    (1.083, 0.395, 1.80518),
    (5.769, 0.088, None),
    (-2.007, 0.191, 1.51633),
    (0.533, 0.187, None),
    (-1.067, 0.574, 1.76182),  # 15
    (0.653, 0.459, 1.788),
    (-1.221, 0.064, None),
    (0.688, 0.757, 1.788),
    (1.82, 0.192, None),
    (-0.396, 0.191, 1.80518),  # 20
    (1.861, 0.064, None),
    (-2.1, 0.37, 1.62041),
    (-0.778, 0.064, None),
    (2.787, 0.75, 1.762),
    (-0.81, 0.191, 1.788),  # 25
    (-2.108, 0.533, None),
    (INF, 1.975, 1.5592),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10809520B2/example-6")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, angle=59.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
