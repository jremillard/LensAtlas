"""Zoom lens, 6 elements, 6.3 to 17.96 mm, f/2.88 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (16.298, 1.771, 8.65, 0.5890462),
    2: (7.821, 10.168, 6.189, 0.5886237),
    3: (2.055, 19.975, 5.045, 0.5883642),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00057112964, -1.252671e-05, 1.3549573e-07, -2.5161573e-10),
    2: (0.0, 9.341633e-05, -9.4560466e-06, -6.7396767e-07, 0.0),
    6: (0.0, -0.00046095188, -1.0681392e-06, -4.4623091e-07, 1.7036152e-08),
    10: (0.0, 3.8492636e-05, 1.2038875e-05, 6.6864313e-07, 0.0),
    11: (0.0, -0.00025929376, 5.4165267e-07, 2.8014142e-07, 0.0),
    12: (0.0, -0.00050826613, 1.9095497e-06, 6.6285447e-07, 0.0),
    13: (0.0, -0.00024468619, 1.0737027e-06, 3.9795014e-07, 3.0605139e-09),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-25.0, 1.8, 1.53048),  # 1
        (5.668, 3.2, None),
        (10.359, 2.4, 1.84666),
        (16.5, d4, None),
        (INF, 0.4, None),  # 5
        (7.9, 2.809, 1.53048),
        (-23.876, 1.5, None),
        (22.299, 1.2, 1.84666),
        (6.5, 1.238, None),
        (20.417, 1.545, 1.53048),  # 10
        (-11.254, d11, None),
        (-18.151, 2.6, 1.53048),
        (-10.5, d13, None),
        (INF, 0.5, 1.54426),
        (INF, 1.0, None),  # 15
        (INF, 0.5, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042652B2/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
