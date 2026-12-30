"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.10001  # from F/10, not given
DISTANCE = 15.0  # of the object

ROWS = [  # radius, thickness, index
    (46.5568, 0.5043, 1.58913),  # 1
    (0.8358, 1.2423, None),
    (INF, 0.369, None),
    (-39.4208, 1.0578, 1.6968),
    (-2.2932, 0.123, None),  # 5
    (8.9076, 1.1193, 1.51728),
    (-2.9702, 0.123, None),
    (2.7349, 1.8696, 1.618),
    (-1.5664, 0.4305, 1.84666),
    (-363.0739, 0.8375442, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4493537A/embodiment-7")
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
out["img"] = focus(lens)
lens = build(ROWS, angle=57.823)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
