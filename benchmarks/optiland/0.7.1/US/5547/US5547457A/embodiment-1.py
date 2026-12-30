"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.249972
DISTANCE = 42.796  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.2853, 1.883),  # 1
    (0.8845, 0.428, None),
    (INF, 0.5492, None),
    (INF, 0.7846, 1.6393),
    (-1.5449, 0.4636, None),  # 5
    (INF, 0.321, 1.883),
    (INF, 0.107, None),
    (INF, 0.2853, 1.883),
    (INF, 0.0214, None),
    (INF, 1.4265, 1.52),  # 10
    (INF, 0.0214, None),
    (INF, 0.428, 1.6228),
    (-2.5678, 0.0713, None),
    (2.1897, 0.9272, 1.65844),
    (-1.3966, 0.271, 1.7552),  # 15
    (2.1897, 0.5421, None),
    (INF, 0.0, None),
    (2.7832, 0.4993, 1.7725),
    (INF, 0.9344, 1.54814),
    (INF, 0.2853, 1.52287),  # 20
    (INF, 0.021, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-1")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
lens = build(ROWS, angle=50.135)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
