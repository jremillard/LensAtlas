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
    (13.168, 3.476, 1.72916),  # 5
    (-37.368, 2.548, None),
    (-10.778, 1.3, 1.80518),
    (31.257, 1.983, None),
    (-13.701, 3.414, 1.804),
    (-11.458, 0.2, None),  # 10
    (-84.987, 2.186, 1.7725),
    (-35.771, 0.2, None),
    (25.288, 5.761, 1.7725),
    (-25.288, 5.95, None),
    (-10.089, 1.5, 1.7859),  # 15
    (-73.98, 1.958, None),
    (-28.963, 6.415, 1.7725),
    (-13.489, 11.0, None),
    (51.915, 4.31, 1.834),
    (-51.915, 5.747, None),  # 20
    (25.159, 1.0, 1.84666),
    (11.444, 2.933, None),
    (34.9, 3.461, 1.72916),
    (-65.507, 6.936, None),
    (-26.968, 6.221, 1.7725),  # 25
    (-10.4, 1.0, 1.62004),
    (-19.332, 0.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6430375B2/embodiment-3")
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
out["f_magnifier_negative"] = focal_length(build(ROWS[20:22]))
print(json.dumps(out))
