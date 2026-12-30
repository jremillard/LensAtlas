"""Endoscope objective with an image inside, 13 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.100219  # from F/10, not given

ROWS = [  # radius, thickness, index
    (INF, 0.528, 1.90043),  # 1
    (-0.524, 0.545, 1.89286),
    (-0.953, 0.218, None),
    (15.047, 0.608, 1.7725),
    (-2.404, 0.615, None),  # 5
    (3.825, 0.673, 1.91082),
    (-4.485, 0.081, None),
    (1.176, 0.718, 2.001),
    (1.757, 0.178, None),
    (-5.833, 0.244, 1.89286),  # 10
    (0.642, 0.324, None),
    (-1.551, 0.475, 1.89286),
    (0.829, 0.722, 1.90043),
    (-1.587, 0.081, None),
    (1.193, 0.553, 1.89286),  # 15
    (-4.597, 0.184, None),
    (INF, 0.148, None),
    (-0.955, 0.244, 1.84666),
    (1.671, 0.108, None),
    (-1.689, 0.534, 1.8515),  # 20
    (-1.029, 0.081, None),
    (4.851, 0.759, 1.618),
    (-0.891, 0.244, 1.89286),
    (-2.532, 1.552, None),
    (INF, 2.558, 1.5592),  # 25
    (INF, 0.244, 1.51633),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10809520B2/example-2")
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
lens = build(ROWS, angle=77.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
