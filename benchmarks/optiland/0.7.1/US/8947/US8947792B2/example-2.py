"""Compact projection lens, 7.2 mm, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.36  # no value depends on it
DISTANCE = 650.0  # of the object

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.0, 0.0015026, 0.0, -0.00072914, 0.0, 0.00015, 0.0, -1.6788e-05, 0.0, 0.0),
    2: (0.0, -0.0039738, 0.0, -0.0018621, 0.0, 0.00061335, 0.0, -0.00012238, 0.0, 0.0),
    7: (0.0, -0.00049174, 0.0, -1.3047e-05, 1.0378e-07, 5.6222e-07, 3.997e-09, -1.1084e-08, 2.0392e-09, -5.9369e-10),
    8: (0.0, 0.00099618, 0.0, -9.6471e-06, -1.9894e-06, 2.547e-07, 7.2949e-08, 6.7227e-09, 6.7573e-10, -8.0647e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.71, 2.82, 1.6336),  # 1
    (-26.17, 0.57, None),
    (INF, 0.9, None),
    (-2.14, 0.6, 1.8467),
    (22.73, 3.33, 1.7725),  # 5
    (-4.38, 0.1, None),
    (6.97, 4.86, 1.5101),
    (-9.7, 2.61, None),
    (INF, 6.1, 1.6385),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8947792B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
