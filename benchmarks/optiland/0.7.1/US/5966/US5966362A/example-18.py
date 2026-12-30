"""Optical disc lens or collimator, 2 elements, 3.734 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it
DISTANCE = 21.342  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.5249, -1.6911e-05, 0.0, 0.0, 0.0),
    2: (-0.90204, 1.6006e-05, -8.6971e-08, -1.7393e-10, 0.0),
    3: (-0.50617, 0.00087233, 8.861e-05, 7.5084e-06, -1.2282e-06),
    4: (-22.551, 0.013184, -0.003629, 0.00062866, -4.9979e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.844, 2.0, 1.4981),  # 1
    (-11.754, 3.0, None),
    (2.13, 2.6, 1.4981),
    (-8.053, 1.57, None),
    (INF, 0.6, 1.58),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5966362A/example-18")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
