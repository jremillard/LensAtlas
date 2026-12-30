"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.25005
DISTANCE = 8.7464  # of the object

ROWS = [  # radius, thickness, index
    (13.8491, 0.2551, 1.883),  # 1
    (0.9446, 0.3644, None),
    (INF, 0.1458, None),
    (INF, 1.6764, 1.883),
    (INF, 0.0802, None),  # 5
    (INF, 0.4665, 1.60342),
    (-1.6603, 0.0729, None),
    (INF, 1.2391, 1.883),
    (INF, 0.0219, None),
    (INF, 0.328, 1.883),  # 10
    (INF, 0.1093, None),
    (INF, 0.2915, 1.883),
    (INF, 0.0219, None),
    (INF, 1.4577, 1.52),
    (INF, 0.0219, None),  # 15
    (INF, 0.4373, 1.6228),
    (-2.6239, 0.0729, None),
    (2.2376, 0.9475, 1.65844),
    (-1.4271, 0.277, 1.7552),
    (2.2376, 0.5539, None),  # 20
    (INF, 0.0, None),
    (2.844, 0.5102, 1.7725),
    (INF, 0.9548, 1.54814),
    (INF, 0.2915, 1.52287),
    (INF, 0.012, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-2")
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
lens = build(ROWS, angle=49.684)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
