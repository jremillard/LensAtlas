"""Camera lens, 6 elements, 57.2 mm, f/5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 181.7  # of the object

ROWS = [  # radius, thickness, index
    (INF, 3.7091, 1.51633),  # 1
    (INF, 2.9673, None),
    (INF, 4.1542, 1.51633),
    (INF, 7.715, None),
    (258.0288, 5.4747, 1.72),  # 5
    (-779.395, 0.2225, None),
    (78.8638, 3.6646, 1.62041),
    (23.0753, 31.1716, None),
    (42.8258, 16.0235, 1.8044),
    (-61.5599, 0.7567, None),  # 10
    (INF, 3.991, None),
    (-35.3511, 2.908, 1.78472),
    (51.7811, 3.0415, None),
    (-39.2398, 4.362, 1.62041),
    (-27.3883, 0.8902, None),  # 15
    (188.8429, 5.1335, 1.61272),
    (-45.986, 19.1392, None),
    (INF, 2.9673, 1.51633),
    (INF, 69.7987, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5001510A/embodiment-1")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
