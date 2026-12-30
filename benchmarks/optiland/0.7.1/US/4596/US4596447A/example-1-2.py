"""Camera lens, 7 elements, 146.522 mm, f/4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.0, -1.8634e-05, 3.0483e-06, 3.9056e-07, -3.2473e-08, -1.0389e-09, 2.0886e-10, -7.6774e-12, 3.9298e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.98, 9.79, 1.7725),  # 1
    (90.1, 4.12, None),
    (-148.21, 2.54, 1.80518),
    (48.14, 8.16, None),
    (87.26, 7.69, 1.70154),  # 5
    (-66.72, 7.65, None),
    (131.0, 7.47, 1.5927),
    (-21.41, 2.54, 1.804),
    (51.83, 0.25, None),
    (35.62, 3.22, 1.49831),  # 10
    (220.05, 0.89, None),
    (INF, 14.23, None),
    (-21.66, 2.54, 1.49171),
    (-33.536, 52.392, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4596447A/example-1-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["bf"] = focus(lens)
print(json.dumps(out))
