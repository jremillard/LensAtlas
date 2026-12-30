"""Endoscope objective, 7 elements, 1 mm, f/3.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.330033

ROWS = [  # radius, thickness, index
    (5.1635, 0.369, 1.883),  # 1
    (0.9388, 0.6126, None),
    (3.8306, 0.2583, 1.7725),
    (2.2149, 0.9078, None),
    (2.8179, 0.5166, 1.72825),  # 5
    (-2.8179, 0.059, None),
    (INF, 0.3247, None),
    (4.9768, 0.8119, 1.58913),
    (-0.8827, 0.2952, 1.80518),
    (-2.0002, 0.0738, None),  # 10
    (INF, 0.369, 1.53172),
    (INF, 0.0738, None),
    (3.0482, 0.6274, 1.6516),
    (-5.5591, 0.3026, None),
    (-1.5381, 0.2214, 1.84666),  # 15
    (-11.0629, 0.3247, None),
    (INF, 0.7381, 1.54869),
    (INF, -0.088485, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-12")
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
lens = build(ROWS, angle=66.36)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
