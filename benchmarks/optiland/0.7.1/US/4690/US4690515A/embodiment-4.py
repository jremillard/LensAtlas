"""Compact projection television lens of three lenses, 103.832 mm F/1.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.225816, -1.05728e-07, 6.91262e-11, -1.48111e-14, 1.69956e-18),
    2: (0.0, 3.75191e-07, 1.26302e-10, -1.32567e-14, 3.16037e-18),
    5: (-0.395441, -2.81e-06, 4.27576e-09, -2.14192e-12, 4.95337e-16),
    6: (1.0617, -1.71377e-06, 1.56053e-09, -5.26639e-13, 5.87926e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (60.499, 22.5, 1.49294),  # 1
    (284.847, 44.18, None),
    (179.596, 11.1, 1.66152),
    (-175.911, 39.97, None),
    (-36.097, 3.5, 1.49294),  # 5
    (-203.611, 12.5, None),
    (INF, 11.3, 1.50701),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690515A/embodiment-4")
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
