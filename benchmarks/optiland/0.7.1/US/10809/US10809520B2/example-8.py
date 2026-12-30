"""Endoscope objective with an image inside, 10 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.0995592  # from F/10, not given

ROWS = [  # radius, thickness, index
    (INF, 0.393, 1.88299),  # 1
    (INF, 0.079, None),
    (INF, 0.416, 2.001),
    (-0.473, 0.628, 1.89286),
    (-1.106, 0.328, None),  # 5
    (1.541, 0.559, 2.001),
    (3.395, 2.785, None),
    (1.491, 0.726, 1.883),
    (-4.662, 0.079, None),
    (-2.877, 0.236, 1.89286),  # 10
    (5.544, 0.57, None),
    (0.937, 0.616, 1.89286),
    (3.675, 0.079, None),
    (INF, 0.063, None),
    (-0.675, 0.236, 1.95906),  # 15
    (1.705, 0.079, None),
    (-1.295, 0.478, 1.83481),
    (-0.783, 0.079, None),
    (1.588, 0.631, 1.72916),
    (-2.008, 0.236, 1.84666),  # 20
    (5.952, 0.348, None),
    (INF, 2.474, 1.5592),
    (INF, 0.236, 1.51633),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10809520B2/example-8")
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
lens = build(ROWS, angle=62.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
