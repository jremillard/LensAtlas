"""Wide projection lens for a liquid crystal television, 21.9 mm, F/1.39, table 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.545  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (14.993329, 9.1332795e-06, -6.1285022e-09, 2.9681535e-12, -2.8040136e-16),
    2: (4.6389408, 8.7577673e-06, -6.8826687e-09, 2.4833651e-12, 1.519012e-16),
    18: (96.816071, -2.032773e-05, 9.6633279e-09, 9.5667094e-13, -9.1837379e-15),
    19: (0.66361237, 4.8277897e-06, 1.7351425e-08, -1.7273377e-11, 1.2118724e-14),
    20: (1.3448458, 4.5566587e-05, -5.5138852e-08, 3.4320102e-11, -8.8926296e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (74.561, 13.427, None),
    (61.252, 3.0, 1.51877),
    (25.86, 9.0, None),
    (37.893, 3.0, 1.51877),  # 5
    (20.5, 14.604, None),
    (-82.0, 2.7, 1.51877),
    (500.0, 0.99065, None),
    (42.858, 5.7, 1.8553),
    (-1000.0, 0.18021, None),  # 10
    (2334.3, 4.9, 1.83945),
    (-49.0, 9.2642, None),
    (-27.05, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-39.265, 6.1262, None),  # 15
    (47.939, 17.5, 1.62293),
    (-100.0, 8.5928, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 9.7711, None),
    (-47.5, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (INF, 3.24, 1.44712),
    (INF, 0.9, 1.51873),
    (INF, 5.5, 1.44712),
    (INF, 4.1, 1.46624),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6299313B1/table-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
