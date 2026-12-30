"""Projection television lens, 100 mm F/1.3, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1740.488  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 0.00019007, 8.8656e-09, -9.9556e-12, 6.2736e-15, 5.5916e-19, 2.7606e-21, 3.6815e-26, -1.3897e-30),
    5: (0.0, 0.0013636, 7.3412e-07, 4.0434e-10, -1.5449e-15, -4.3637e-19, -1.7676e-21, -6.8839e-26, -2.416e-30),
    8: (0.0, -0.02002, 9.325e-06, -4.8121e-09, -1.3343e-12, 1.9717e-15, 5.6207e-19, -9.461e-22, 2.3969e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.55, 19.7, 1.517),  # 1
    (1926.62, 0.9, None),
    (62.7, 19.6, 1.491),
    (-107.96, 2.9, 1.592),
    (66.41, 45.8, None),  # 5
    (84.99, 12.8, 1.589),
    (-171.71, 29.7, None),
    (INF, 2.8, 1.491),
    (346.16, 3.1, None),
    (368.34, 4.2, 1.536),  # 10
    (304.7, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4530575A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
print(json.dumps(out))
