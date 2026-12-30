"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.249977
DISTANCE = 28.9013  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.883),  # 1
    (-4.931, 0.1143, None),
    (1.6052, 0.2685, 1.72),
    (-3.5196, 0.1214, 1.51633),
    (1.1709, 0.1429, None),  # 5
    (-1.4803, 0.2857, 1.51633),
    (INF, 0.0171, None),
    (INF, 0.1829, None),
    (INF, 0.2457, 1.883),
    (-1.4469, 0.1143, None),  # 10
    (1.2177, 0.4571, 1.60311),
    (-0.632, 0.1714, 1.84666),
    (-1.0526, 0.2057, None),
    (INF, 0.3429, 1.51633),
    (INF, 0.01, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-7")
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
lens = build(ROWS, angle=15.05)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
