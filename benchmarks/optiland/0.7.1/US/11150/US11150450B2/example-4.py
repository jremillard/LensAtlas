"""Zoom lens, 17 elements, 19.051 to 269.075 mm, f/3.59 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d27, d30
    1: (2.242, 31.761, 1.576, 6.382, 1.949, 31.774988),
    2: (35.137, 9.082, 5.179, 2.779, 7.098, 53.765924),
    3: (69.619, 1.313, 5.345, 2.613, 1.975, 90.504224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 2.3605e-06, 2.1209e-07, -2.0777e-09, 2.3951e-11, -4.6069e-14),
    15: (0.0, 3.2494e-05, 1.9433e-07, -1.0779e-09, 1.4428e-11, 0.0),
    22: (0.0, -7.3333e-06, 9.7558e-09, -6.0062e-10, 3.8986e-12, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (121.346, 1.576, 1.84666),  # 1
        (81.008, 9.449, 1.48749),
        (-610.798, 0.131, None),
        (68.193, 6.7, 1.497),
        (226.416, d5, None),  # 5
        (73.532, 1.182, 1.8042),
        (16.028, 8.362, None),
        (-35.028, 1.182, 1.8042),
        (80.052, 0.131, None),
        (34.347, 5.362, 1.84666),  # 10
        (-43.239, 2.06, None),
        (-24.916, 1.182, 1.7725),
        (-642.555, d13, None),
        (24.444, 3.479, 1.58313),
        (-781.367, 2.25, None),  # 15
        (INF, 2.473, None),
        (134.453, 1.182, 1.84666),
        (29.936, 5.51, 1.497),
        (-25.541, d19, None),
        (-161.76, 1.182, 1.7725),  # 20
        (15.099, 3.562, 1.68893),
        (54.11, d22, None),
        (-3364.237, 2.985, 1.58913),
        (-29.448, 1.266, None),
        (22.776, 5.258, 1.54814),  # 25
        (-30.258, 1.313, 1.92119),
        (-731.583, d27, None),
        (737.883, 1.887, 1.84666),
        (-61.147, 1.182, 1.7725),
        (34.326, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150450B2/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
