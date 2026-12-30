"""Projection television lens, 100 mm F/1.05, embodiment 4. Optiland 0.7.1.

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
DISTANCE = 2097.016  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -7.1709e-08, -7.9147e-12, 1.0125e-13, -2.1442e-17, 0.0, 0.0, 0.0),
    2: (0.0, 4.0397e-07, 1.4996e-10, 8.1032e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.4829e-06, 3.1587e-09, -1.993e-12, 6.3341e-16, 6.1376e-20, 2.7615e-23, 4.2441e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (108.49, 15.71, 1.491),  # 1
    (243.3, 16.15, None),
    (80.26, 12.4, 1.62),
    (288.7, 8.6, None),
    (219.49, 3.44, 1.805),  # 5
    (68.73, 10.0, None),
    (83.89, 21.36, 1.62),
    (-104.29, 49.32, None),
    (-40.82, 3.44, 1.491),
    (INF, 6.64, 1.41),  # 10
    (INF, 10.33, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-4")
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
