"""Projection television lens, 134.08 mm F/1.18. Optiland 0.7.1.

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
    1: (0.0, -8.255398e-08, -6.631743e-12, 2.421203e-15, -4.982642e-19),
    3: (0.0, -9.678115e-08, 7.935195e-12, -9.401774e-15, 7.31513e-19),
    6: (-3.5, -4.548829e-08, -1.385337e-11, 2.155369e-15, -3.659516e-19),
    7: (-1.0, -2.067195e-07, -1.038184e-10, 1.031064e-14, -7.903129e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (205.836, 10.0, 1.49397),  # 1
    (830.02, 60.0, None),
    (119.15, 10.0, 1.49397),
    (166.558, 32.0, None),
    (152.31, 22.0, 1.49397),  # 5
    (-150.573, 87.0, None),
    (-50.148, 6.0, 1.49397),
    (-1000.0, 5.0, None),
    (INF, 10.0, 1.51953),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4603950A/embodiment-2")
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
