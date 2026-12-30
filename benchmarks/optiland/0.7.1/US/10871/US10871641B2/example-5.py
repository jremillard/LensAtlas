"""Endoscope objective with an image inside, 13 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.100056  # from F/10, not given

ROWS = [  # radius, thickness, index
    (INF, 0.25, 2.001),  # 1
    (INF, 0.05, None),
    (INF, 0.552, 1.5168),
    (-0.515, 0.085, None),
    (-126.275, 0.4, 1.89286),  # 5
    (1.132, 1.053, 1.84666),
    (-1.511, 0.362, None),
    (2.252, 1.299, 1.8919),
    (-10.277, 0.085, None),
    (1.011, 0.551, 2.001),  # 10
    (1.499, 0.118, None),
    (-9.557, 0.255, 1.89286),
    (0.511, 0.365, None),
    (-0.972, 0.682, 1.85896),
    (0.723, 0.536, 1.8515),  # 15
    (-1.317, 0.085, None),
    (1.19, 0.415, 1.89286),
    (-5.203, 0.26, None),
    (INF, 0.15, None),
    (-1.014, 0.789, 1.89286),  # 20
    (1.478, 0.096, None),
    (-2.33, 0.485, 1.83481),
    (-1.402, 0.085, None),
    (3.931, 0.601, 1.59522),
    (-0.999, 0.255, 1.78472),  # 25
    (-2.235, 1.622, None),
    (INF, 2.971, 1.51633),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10871641B2/example-5")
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
lens = build(ROWS, angle=84.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
