"""F-theta lens, 4 elements, 426.4 mm, for three colors. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 8.52973

ROWS = [  # radius, thickness, index
    (INF, 24.0, None),  # 1
    (-33.0678, 10.634, 1.529),
    (-44.642, 0.925, None),
    (-341.05, 7.654, 1.641),
    (-85.6131, 0.836, None),  # 5
    (423.736, 12.55, 1.785),
    (129.48, 6.034, None),
    (139.081, 19.689, 1.62),
    (403.727, 316.013, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5835280A/lens-70")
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
lens = build(ROWS, angle=9.0)
out["ih_1"] = chief_ray_height(lens)
lens = build(ROWS, angle=18.0)
out["ih_2"] = chief_ray_height(lens)
lens = build(ROWS, angle=27.0)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
