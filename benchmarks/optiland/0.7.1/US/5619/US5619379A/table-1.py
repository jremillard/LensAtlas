"""Aspheric eyepiece with a long eye distance, 4 elements, 10 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, 0.001146, -1.926e-05, 4.956e-09, -7.384e-09),
    8: (0.827, 0.0002752, -1.046e-05, -1.604e-06, 1.349e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 13.1, None),  # 1
    (183.97, 4.5, 1.6204),
    (-14.37, 0.2, None),
    (14.72, 8.0, 1.6204),
    (-11.88, 2.0, 1.7847),  # 5
    (247.5, 11.67, None),
    (18.06, 2.0, 1.4911),
    (7.875, -5.442562, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5619379A/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_G1"] = focal_length(build(ROWS[6:8], first=7))
out["f_G2"] = focal_length(build(ROWS[1:6], first=2))
print(json.dumps(out))
