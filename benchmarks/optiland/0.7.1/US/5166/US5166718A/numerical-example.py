"""Viewfinder with relay lens for a single-lens reflex camera, 11 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.83  # no value depends on it
DISTANCE = 0.5  # of the object

ROWS = [  # radius, thickness, index
    (INF, 2.0, 1.51633),  # 1
    (-20.0, 1.5, None),
    (INF, 28.0, 1.51633),
    (INF, 1.5, None),
    (37.4745, 2.2, 1.7725),  # 5
    (-33.581, 0.15, None),
    (6.175, 2.5, 1.6968),
    (5.047, 4.2, None),
    (-5.6973, 0.8, 1.84666),
    (8697.76, 0.6, None),  # 10
    (-28.6573, 3.9, 1.62299),
    (-8.2537, 0.15, None),
    (51.1909, 3.8, 1.7725),
    (-17.32, 39.33, None),
    (INF, 26.44, None),  # 15
    (76.078, 3.4, 1.6968),
    (-36.474, 0.15, None),
    (23.464, 3.2, 1.60311),
    (163.09, 0.15, None),
    (13.366, 5.7, 1.60311),  # 20
    (-49.852, 1.0, 1.72825),
    (9.368, 18.0, None),
    (INF, 0.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5166718A/numerical-example")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
out["f_field"] = focal_length(build(ROWS[0:2]))
out["f_relay"] = focal_length(build(ROWS[4:14]))
out["f_eye"] = focal_length(build(ROWS[15:22]))
lens = build(ROWS, distance=DISTANCE)
out["m_relay"] = abs(magnification(lens))
print(json.dumps(out))
