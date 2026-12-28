"""US4232940A/embodiment-1: microscope objective, 13 elements, 1 mm, NA 1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.74

ROWS = [  # radius, thickness, index
    (-3.1388, 1.0934, 1.50378),  # 1
    (3.8974, 1.4803, 1.78472),
    (-20.0448, 5.3931, None),
    (-3.6272, 0.6143, 1.6134),
    (5.0522, 2.2727, 1.43389),  # 5
    (-3.32, 0.0614, None),
    (102.7113, 0.6143, 1.6134),
    (4.4238, 2.6044, 1.43389),
    (-3.3477, 0.6143, 1.6134),
    (-8.519, 0.5344, None),  # 10
    (5.9386, 3.317, 1.43389),
    (-4.355, 0.6143, 1.74),
    (6.6972, 3.016, 1.755),
    (-7.4939, 0.0307, None),
    (3.5319, 1.5971, 1.72342),  # 15
    (7.0921, 0.0123, None),
    (1.6929, 1.7568, 1.883),
    (0.4607, 0.4484, 1.51742),
    (INF, 0.18678, 1.515),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4232940A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
