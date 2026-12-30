"""Wide-angle lens, 4 elements, 1 mm, f/5.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.199203

ROWS = [  # radius, thickness, index
    (INF, 0.208, 1.7682),  # 1
    (0.7696, 0.3432, None),
    (INF, 0.1352, None),
    (INF, 0.416, 1.52287),
    (INF, 0.0416, None),  # 5
    (1.765, 0.7072, 1.84666),
    (INF, 0.104, None),
    (INF, 0.0312, None),
    (INF, 0.5512, 1.72916),
    (-1.324, 0.0208, None),  # 10
    (INF, 0.0312, None),
    (INF, 1.0401, 1.494),
    (INF, 0.624, None),
    (INF, 0.0312, None),
    (6.3007, 0.7072, 1.883),  # 15
    (INF, 0.0104, 1.56384),
    (INF, 0.416, 1.511),
    (INF, 0.0088, 1.56384),
    (INF, 0.0, None),
    (INF, 0.0674, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US7085064B2/data-4")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)]))
lens = build(ROWS, angle=58.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
