"""Eyepiece for an electronic viewfinder, 5 elements, 32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -6.18e-06, -1.73e-09, -1.14e-11),
    7: (0.0, 8.09e-06, -7.99e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 28.1, None),  # 1
    (-16.38, 2.0, 1.673),
    (-40.04, 0.5, None),
    (100.6, 10.0, 1.487),
    (-29.1, 0.5, None),  # 5
    (199.096, 9.7, 1.531),
    (-28.701, 2.5, None),
    (26.85, 10.8, 1.773),
    (-76.8, 3.5, 1.698),
    (16.1, 19.2, None),  # 10
    (INF, 1.0, 1.516),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9420186B2/embodiment")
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
