"""Lens that watches the eye through a finder eyepiece, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3  # not given in the patent
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.10253, -8.4689e-05, -2.01808e-07, 0.0),
    3: (-2.99198, 0.0, 0.0, 0.0),
    4: (3.02129, -3.68903, 22.8027, -36.0645),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.6334, 3.5, 1.48484),  # 1
    (-13.336, 8.8, None),
    (0.84775, 1.0, 1.48484),
    (-1.26282, 0.772036, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6097892A/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
out["f_eyepiece"] = focal_length(build(ROWS[0:2], first=1))
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
