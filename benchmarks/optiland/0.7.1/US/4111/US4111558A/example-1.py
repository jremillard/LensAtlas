"""Camera lens, 9 elements, 5.5 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.0846e-05, -4.9415e-08, 4.0783e-11, 1.6506e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.7136, 2.0, 1.72),  # 1
    (15.1664, 8.48, None),
    (870.701, 2.94, 1.80518),
    (-65.178, 0.15, None),
    (20.854, 0.81, 1.72),  # 5
    (8.4041, 5.0, None),
    (52.795, 18.93, 1.80518),
    (-18.746, 0.61, None),
    (-10.4516, 1.0, 1.62041),
    (-15.051, 1.04, None),  # 10
    (-158.269, 5.62, 1.7725),
    (-16.2677, 2.2, 1.84666),
    (16.3345, 0.71, None),
    (24.348, 3.88, 1.64),
    (-13.039, 0.15, None),  # 15
    (19.202, 2.15, 1.6516),
    (-66.419, 14.8, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4111558A/example-1")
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
