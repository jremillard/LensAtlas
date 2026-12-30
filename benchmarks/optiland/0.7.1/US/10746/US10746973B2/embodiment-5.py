"""Camera lens for visible and infrared light, 6 elements, 4.714 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.96417

ROWS = [  # radius, thickness, index
    (23.10516481, 2.0, 1.658),  # 1
    (4.084495136, 8.628, None),
    (INF, 0.2, None),
    (62.62001215, 4.198, 1.806),
    (-5.44047608, 0.394, None),  # 5
    (-4.893147528, 2.0, 2.002),
    (-11.17259591, 0.2, None),
    (40.96588298, 4.273, 1.497),
    (-9.89586665, 0.2, None),
    (10.87373192, 4.359, 1.497),  # 10
    (-32.669358, 0.795, None),
    (-14.99959297, 2.0, 2.002),
    (-62.18124811, 3.754, None),
    (INF, 1.192, 1.517),
    (INF, 0.808, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10746973B2/embodiment-5")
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
lens = build(ROWS, angle=70.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
