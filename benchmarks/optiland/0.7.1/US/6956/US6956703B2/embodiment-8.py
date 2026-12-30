"""Endoscope objective, 5 elements, 1 mm, f/3.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27248

ROWS = [  # radius, thickness, index
    (INF, 0.3631, 1.883),  # 1
    (0.8024, 0.3631, None),
    (2.1189, 0.7262, 1.51633),
    (INF, 0.2723, None),
    (INF, 0.0545, None),  # 5
    (INF, 1.4523, 1.883),
    (-1.9299, 0.2178, None),
    (2.9537, 1.1269, 1.72916),
    (-1.3051, 0.7, 1.84666),
    (-10.753, 0.6789, None),  # 10
    (INF, 0.7262, 1.883),
    (INF, 0.422097, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6956703B2/embodiment-8")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=58.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
