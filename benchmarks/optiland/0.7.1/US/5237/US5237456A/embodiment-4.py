"""Projection lens for a television tube, 135.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2873.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.939e-07, -5.5931e-12, 5.0354e-16, 3.2444e-19),
    3: (0.0, -5.4609e-07, -3.6923e-12, -3.9201e-14, 2.8825e-18),
    7: (0.0, -1.586e-07, -9.5835e-11, 2.291e-14, -3.485e-18),
    13: (0.0, 4.9521e-07, -3.1526e-10, 2.2888e-13, -6.4687e-17),
    14: (0.0, -3.3219e-07, -1.6638e-11, 1.4466e-13, 3.6326e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (114.445, 23.93, 1.49037),  # 1
    (429.377, 1.0, None),
    (74.862, 6.0, 1.49037),
    (71.846, 31.32, None),
    (-445.934, 4.0, 1.58557),  # 5
    (84.458, 31.54, 1.49037),
    (4413.017, 1.0, None),
    (100.64, 29.67, 1.58913),
    (-309.463, 1.0, None),
    (227.188, 9.08, 1.58913),  # 10
    (705.373, 13.17, None),
    (437.044, 10.0, 1.48928),
    (1398.595, 37.18, None),
    (-50.915, 5.0, 1.48874),
    (-65.0, 15.0, 1.4366),  # 15
    (INF, 14.1, 1.55206),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5237456A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
