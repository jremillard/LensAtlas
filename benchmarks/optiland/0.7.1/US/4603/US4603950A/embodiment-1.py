"""Projection television lens, 134.115 mm F/1.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.531  # um
STOP = 3  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.338372e-08, -4.898615e-12, 1.589234e-15, -3.713102e-19),
    3: (0.0, -9.699471e-08, 5.23779e-12, -7.595132e-15, 6.318694e-19),
    6: (-3.5, -3.986701e-08, -1.130604e-11, 2.190766e-15, -3.620652e-19),
    7: (-1.0, -1.974215e-07, -8.182484e-11, 9.704079e-16, 1.116255e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (205.166, 10.0, 1.49397),  # 1
    (782.238, 52.0, None),
    (118.384, 10.0, 1.49397),
    (165.936, 40.0, None),
    (148.675, 22.0, 1.49397),  # 5
    (-151.726, 86.0, None),
    (-49.814, 6.0, 1.49397),
    (-1000.0, 5.0, None),
    (INF, 10.0, 1.51953),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4603950A/embodiment-1")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
