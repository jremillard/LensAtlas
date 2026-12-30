"""Projection lens, 7 elements, 19.5039 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.98  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    11: (-0.421482, -0.00034, 1.39e-06, 1.34e-07, -2.26e-09, 1.58e-11, -5.02e-14, 0.0),
    12: (0.87712, -0.000294, 2.14e-06, 1.17e-07, -2.09e-09, 1.72e-11, -6.77e-14, 0.0),
    15: (-0.106967, -0.000387, -4.7e-06, 5e-08, 1.71e-09, -1.67e-10, 4.28e-12, -3.64e-14),
    16: (0.0, -0.00021, -1.3e-05, 1.81e-07, -2.69e-09, 3.71e-11, 4.87e-13, -1.17e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.687284, 6.184, 1.801),  # 1
    (85.115112, 2.049, None),
    (-200.564989, 0.85, 1.548),
    (7.621756, 5.264, None),
    (INF, 1.093, None),  # 5
    (-11.617984, 1.716, 1.762),
    (15.162842, 5.102, 1.772),
    (-15.807298, 0.222, None),
    (22.212781, 6.0, 1.772),
    (-29.263385, 3.269, None),  # 10
    (-25.376039, 0.982, 1.531),
    (-25.150658, 1.2, None),
    (INF, 17.5, 1.517),
    (INF, 0.15, None),
    (15.676727, 2.266, 1.492),  # 15
    (19.526936, 0.821, None),
    (INF, 0.7, 1.517),
    (INF, -0.3489521, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8218252B2/example-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
