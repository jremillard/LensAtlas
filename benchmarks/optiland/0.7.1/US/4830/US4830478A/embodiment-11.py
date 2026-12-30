"""Projection television lens, 100 mm F/1.05, embodiment 11. Optiland 0.7.1.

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
DISTANCE = 2098.112  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.8304e-08, 1.8313e-10, -9.9077e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 7.1434e-07, 2.3211e-10, -7.9948e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 3.5926e-07, 3.0957e-09, -2.567e-12, 7.8909e-16, 8.6315e-20, 2.9372e-23, 4.2101e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.4, 14.87, 1.491),  # 1
    (153.55, 13.24, None),
    (111.11, 11.72, 1.491),
    (-624.62, 10.6, None),
    (904.81, 3.44, 1.592),  # 5
    (64.25, 11.83, None),
    (82.73, 21.84, 1.62),
    (-98.88, 48.68, None),
    (-40.67, 3.45, 1.491),
    (INF, 3.97, None),  # 10
    (INF, 10.34, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-11")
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
