"""Objective for a blue-laser optical disc, two elements, f 1.58 mm, NA 0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 1  # not given in the patent
EPD = 0.079  # no value depends on it
DISTANCE = 23.607  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.16256, -0.014313, 0.0050357, -0.0057938, 0.0012028, 4.7099e-05, -0.00011896, -8.2031e-05, 6.6887e-05, -1.5902e-05),
    2: (0.0, 0.051702, -0.011972, -0.017485, 0.0069737, -0.0086009, 0.003712, 0.0, 0.0, 0.0),
    3: (-0.65244, 0.18392, -0.20103, 0.71541, -0.6115, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.646, 2.4, 1.52469),  # 1
    (12.904, 0.1, None),
    (0.839, 1.1, 1.59966),
    (INF, 0.15, None),
    (INF, 0.01, 1.61949),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665130B2/example-8")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = None  # this program cannot calculate it
print(json.dumps(out))
