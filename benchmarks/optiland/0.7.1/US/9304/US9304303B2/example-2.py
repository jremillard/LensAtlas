"""Zoom lens, 16 elements, 4.69 to 88.83 mm, f/3.1 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d20, d23, d27
    1: (0.6, 16.607, 4.441, 4.801, 2.513424),
    2: (11.383, 6.164, 8.211, 15.726, 2.528163),
    3: (22.549, 0.1, 10.011, 20.35, 2.525996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0192, -0.0001564794, -8.7841026e-06, 5.7296279e-07, -2.3904675e-08),
    19: (0.0, 0.0011598099, 0.00014428944, -5.7810222e-06, 1.0520578e-07),
    20: (0.0, 0.001884528, 0.00014585656, -2.6862244e-06, 8.6458149e-08),
    24: (0.0, -0.0019347488, 0.00014096575, -7.7666941e-06, -1.8451296e-09),
    25: (0.0, -0.0024212416, 0.00028446863, -1.8172092e-05, 2.913665e-07),
}  # fmt: skip


def rows(d5, d11, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (74.079, 0.8, 1.90366),  # 1
        (23.287, 3.809, 1.497),
        (-124.194, 0.1, None),
        (23.579, 2.753, 1.7725),
        (219.882, d5, None),  # 5
        (140.3, 0.6, 1.91082),
        (8.552, 2.556, None),
        (-9.692, 0.5, 1.883),
        (9.118, 0.01, 1.514),
        (9.118, 1.511, 1.94595),  # 10
        (-63.842, d11, None),
        (INF, 0.4, None),
        (6.783, 1.767, 1.76802),
        (34.184, 0.01, 1.514),
        (34.184, 0.5, 1.80518),  # 15
        (7.613, 0.01, 1.514),
        (7.613, 1.8, 1.65844),
        (18.731, 1.153, None),
        (-23.657, 1.013, 1.53048),
        (-16.222, d20, None),  # 20
        (9.854, 2.343, 1.58913),
        (-34.329, 0.4, 1.8061),
        (24.531, d23, None),
        (26.601, 1.355, 1.53048),
        (150.05, 0.3, None),  # 25
        (INF, 0.6, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304303B2/example-2")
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
