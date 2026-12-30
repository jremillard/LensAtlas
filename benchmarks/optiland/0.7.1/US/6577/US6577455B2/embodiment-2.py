"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ROWS = [  # radius, thickness, index
    (68.07931, 1.199998, 1.7225),  # 1
    (48.69936, 9.652649, None),
    (65.43887, 1.199995, 1.80645),
    (46.01268, 11.66961, None),
    (88.95522, 11.28888, 1.78472),  # 5
    (-369.6945, 2.252814, None),
    (74.67734, 6.358819, 1.6228),
    (25.00916, 14.52073, None),
    (-72.6193, 1.199957, 1.518229),
    (38.62474, 18.87486, None),  # 10
    (169.8991, 10.34046, 1.61765),
    (-38.64463, 0.1999944, None),
    (1655.198, 1.199997, 1.603112),
    (25.3659, 25.58402, None),
    (52.17227, 13.7382, 1.7552),  # 15
    (-274.212, 5.313874, None),
    (-50.31065, 25.00001, 1.568832),
    (-43.98929, 5.715987, None),
    (-66.74684, 7.933292, 1.78472),
    (36.74598, 5.215749, 1.5168),  # 20
    (-47.31552, 2.028399, None),
    (-312.8571, 2.0, 1.625882),
    (-214.6567, 0.199994, None),
    (66.4212, 18.109, 1.72),
    (-128.1075, 48.46352, None),  # 25
    (30.0, 6.0, 1.5168),
    (INF, 1.1, None),
    (INF, 2.74, 1.471693),
    (INF, 1.629275, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6577455B2/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_front"] = focal_length(build(ROWS[0:25]))
print(json.dumps(out))
