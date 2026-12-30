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
EPD = 0.250012
DISTANCE = 31.5315  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.1802, 1.51633),  # 1
    (0.7423, 0.1802, None),
    (INF, 0.5135, None),
    (2.5468, 0.2973, 1.617),
    (-2.5468, 0.1757, None),  # 5
    (INF, 0.2027, 1.883),
    (INF, 0.0676, None),
    (INF, 0.1802, 1.883),
    (INF, 0.0135, None),
    (INF, 0.9009, 1.52),  # 10
    (INF, 0.0135, None),
    (INF, 0.2703, 1.6228),
    (-1.6216, 0.045, None),
    (1.3829, 0.5856, 1.65844),
    (-0.882, 0.1712, 1.7552),  # 15
    (1.3829, 0.3423, None),
    (INF, 0.0, None),
    (1.7577, 0.3153, 1.7725),
    (INF, 0.5901, 1.54814),
    (INF, 0.1802, 1.52287),  # 20
    (INF, -0.002, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-3")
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
lens = build(ROWS, angle=29.498)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
