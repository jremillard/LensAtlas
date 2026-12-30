"""Endoscope objective, 6 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.333333

ROWS = [  # radius, thickness, index
    (4.3525, 0.339, 1.883),  # 1
    (0.7946, 0.8793, None),
    (INF, 0.339, 1.53172),
    (INF, 0.1627, None),
    (2.5566, 0.4746, 1.72825),  # 5
    (-2.5566, 0.1182, None),
    (INF, 0.2585, None),
    (4.6183, 0.6183, 1.58913),
    (-0.8237, 0.2712, 1.80518),
    (-1.6936, 0.1794, None),  # 10
    (2.4014, 0.4746, 1.6583),
    (-32.2502, 0.2936, None),
    (-1.2908, 0.2373, 1.80518),
    (-7.7878, 0.3276, None),
    (INF, 0.678, 1.54869),  # 15
    (INF, -0.106652, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-7")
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
lens = build(ROWS, angle=60.41)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
