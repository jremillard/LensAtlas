"""Viewfinder with relay lens for a reflex camera, magnification 0.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (105.0, 7.4, 1.56883),  # 1
    (INF, 0.0, None),
    (INF, 115.862, 1.56883),
    (INF, 1.5, None),
    (14.695, 3.331, 1.72916),  # 5
    (-32.759, 2.02, None),
    (-10.179, 1.3, 1.80518),
    (35.639, 2.301, None),
    (-15.438, 3.047, 1.804),
    (-10.931, 0.2, None),  # 10
    (132.147, 2.656, 1.7725),
    (-36.027, 0.2, None),
    (35.926, 5.459, 1.7725),
    (-21.292, 3.962, None),
    (-11.231, 1.5, 1.7859),  # 15
    (51.84, 4.549, None),
    (-28.584, 7.0, 1.7859),
    (-13.909, 10.914, None),
    (-51.359, 3.377, 1.85),
    (-24.627, 0.2, None),  # 20
    (40.205, 3.952, 1.7),
    (-161.366, 0.15, None),
    (17.323, 1.0, 1.84666),
    (10.581, 16.578, None),
    (-64.954, 4.804, 1.7725),  # 25
    (-11.45, 1.0, 1.6398),
    (-22.086, 0.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6430375B2/embodiment-5")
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


out = {}
out["f_relay"] = focal_length(build(ROWS[4:18]))
out["f_magnifier"] = focal_length(build(ROWS[18:27]))
out["f_relay_negative"] = focal_length(build(ROWS[14:16]))
out["f_magnifier_negative"] = focal_length(build(ROWS[22:24]))
print(json.dumps(out))
