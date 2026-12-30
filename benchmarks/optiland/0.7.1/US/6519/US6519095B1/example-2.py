"""Zoom lens, 8 elements, 39.043 to 152.144 mm, f/4.74 to 12.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d15
    1: (1.99, 10.344, 7.576917),
    2: (6.483, 5.862, 20.56956),
    3: (11.526, 0.799, 62.386634),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00021023, 1.562e-06, 1.3219e-07, 7.489e-10),
    9: (0.0, -1.1209e-05, -4.0393e-06, 1.6067e-07, -3.8731e-09),
    10: (0.0, 3.3143e-05, -4.029e-07, 2.9193e-08, -5.1135e-10),
    12: (0.0, 3.1433e-06, 8.9492e-08, -1.257e-08, 1.0376e-11),
    14: (0.0, 4.2689e-05, 9.4049e-07, -1.3727e-08, 3.132e-10),
}  # fmt: skip


def rows(d3, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (14.177, 3.35, 1.51633),  # 1
        (-101.393, 1.0, 1.74077),
        (69.734, d3, None),
        (-75.376, 1.0, 1.801),
        (6.331, 2.0, 1.69895),  # 5
        (241.29, 1.0, None),
        (INF, 3.0, None),
        (-290.082, 1.78, 1.48749),
        (-9.025, d9, None),
        (-22.366, 0.981, 1.6968),  # 10
        (1541.997, 0.913, None),
        (-76.68, 2.72, 1.84666),
        (-26.947, 2.473, None),
        (-10.386, 1.12, 1.7725),
        (-39.172, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519095B1/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
