"""Camera lens, 7 elements, 3.54 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 2.52857

ROWS = [  # radius, thickness, index
    (12.342, 0.9, 1.883),  # 1
    (4.161, 2.83, None),
    (45.985, 0.7, 1.65844),
    (5.83, 1.44, None),
    (76.11, 1.99, 1.83481),  # 5
    (-9.6, 1.1, None),
    (9.066, 2.31, 1.7725),
    (-10.447, 0.7, None),
    (INF, 1.82, None),
    (-5.31, 0.7, 1.84666),  # 10
    (6.564, 0.28, None),
    (24.75, 2.19, 1.7725),
    (-5.31, 0.1, None),
    (10.77, 2.41, 1.7725),
    (-17.646, 3.22, None),  # 15
    (INF, 1.29, 1.51633),
    (INF, -0.005772, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5625497A/table-4")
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
lens = build(ROWS, angle=42.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
