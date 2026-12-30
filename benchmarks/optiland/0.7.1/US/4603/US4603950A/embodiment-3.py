"""Projection television lens, 133.18 mm F/1.17. Optiland 0.7.1.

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
    1: (0.0, -6.857408e-08, -3.088194e-12, 1.494529e-15, -3.949006e-19),
    3: (0.0, -8.396169e-08, -8.889261e-12, -1.569215e-15, -1.548692e-19),
    6: (-3.5, -1.526258e-08, -3.35477e-11, 1.358833e-14, -2.310083e-18),
    7: (-1.0, -6.069569e-07, 3.456111e-10, -1.650687e-13, 2.463624e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (198.849, 10.0, 1.49397),  # 1
    (874.182, 44.0, None),
    (119.071, 10.0, 1.49397),
    (163.86, 48.0, None),
    (141.441, 22.0, 1.49397),  # 5
    (-152.328, 82.0, None),
    (-49.821, 6.0, 1.49397),
    (-1000.0, 5.0, None),
    (INF, 10.0, 1.51953),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4603950A/embodiment-3")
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
