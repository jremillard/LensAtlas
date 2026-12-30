"""Disc lens for direct laser light, NA 0.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.8  # um
STOP = 2  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 0.067  # of the object
OBJECT_INDEX = 1.49

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.062371, -0.035855, -0.034573, -0.0010152),
    3: (0.0, 0.094476, -0.31391, -3.4388e-05, 2.6302e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.643, None),  # 1
    (1.2686, 1.356, 2.1),
    (-3.6447, 0.44, None),
    (INF, 0.267, 1.57147),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4765723A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["m"] = magnification(lens)
print(json.dumps(out))
