"""Stereo endoscope with relay lenses, embodiment 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.25  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.5, None),
    (-27.1944, 0.5, 1.883),
    (1.6149, 0.4, None),
    (INF, 0.648, 1.8061),  # 5
    (INF, 8.0, 1.8061),
    (-5.941, 0.3, None),
    (34.5218, 1.405, 1.60311),
    (-44.4283, 1.636, None),
    (10.5798, 11.91, 1.60311),  # 10
    (-9.6402, 1.0, 1.84666),
    (5.5533, 1.354, None),
    (16.9402, 1.0, 1.84666),
    (5.6237, 2.775, 1.60311),
    (-11.8857, 0.3, None),  # 15
    (9.6717, 2.054, 1.72916),
    (67.8305, 12.0, None),
    (19.4101, 30.497, 1.51633),
    (-9.3708, 1.0, 1.85026),
    (-18.4223, 0.3, None),  # 20
    (37.3503, 1.0, 1.8061),
    (INF, 29.679, 1.51633),
    (INF, 1.0, 1.8061),
    (-37.3503, 0.3, None),
    (18.4223, 1.0, 1.85026),  # 25
    (9.3708, 30.497, 1.51633),
    (-19.4101, 14.0, None),
    (19.4101, 30.497, 1.51633),
    (-9.3708, 1.0, 1.85026),
    (-18.4223, 0.3, None),  # 30
    (37.3503, 1.0, 1.8061),
    (INF, 29.679, 1.51633),
    (INF, 1.0, 1.8061),
    (-37.3503, 0.3, None),
    (18.4223, 1.0, 1.85026),  # 35
    (9.3708, 30.497, 1.51633),
    (-19.4101, 14.0, None),
    (19.4101, 30.497, 1.51633),
    (-9.3708, 1.0, 1.85026),
    (-18.4223, 0.3, None),  # 40
    (37.3503, 1.0, 1.8061),
    (INF, 29.679, 1.51633),
    (INF, 1.0, 1.8061),
    (-37.3503, 0.3, None),
    (18.4223, 1.0, 1.85026),  # 45
    (9.3708, 30.497, 1.51633),
    (-19.4101, 19.0, None),
    (-14.3213, 7.0, 1.72916),
    (-11.096, 0.3, None),
    (33.114, 1.047, 1.618),  # 50
    (9.1082, 7.0, 1.5927),
    (67.5887, 3.277, None),
    (-9.9528, 7.0, 1.7552),
    (41.3894, 10.0, 1.72916),
    (-19.8178, 3.0, None),  # 55
    (-63.2683, 7.0, 1.816),
    (-41.6536, 6.621, None),
    (20.1426, 2.426, 1.51633),
    (-122.3553, 5.0, 1.78472),
    (32.7733, 2.0, None),  # 60
    (21.5258, 5.0, 1.5725),
    (563.409, 36.001, None),  # 62
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-11")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
