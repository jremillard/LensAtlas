"""Zoom lens, 15 elements, 9 to 72 mm, f/2 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d12, d21, d27, d29
    1: (0.8, 24.3166, 11.947, 8.295, 1.0),
    2: (15.0809, 10.0356, 10.236, 10.0057, 1.0),
    3: (23.1166, 2.0, 16.158, 4.0849, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 1.5747e-05, 9.9334e-08, -1.9838e-09),
    14: (0.0, -3.7311e-05, -1.549e-07, 1.5564e-09),
    26: (0.0, -4.3618e-05, -1.5699e-07, -4.0177e-09),
}  # fmt: skip


def rows(d6, d12, d21, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (53.4014, 1.4, 1.80518),  # 1
        (42.3641, 5.1, 1.603),
        (-490.5198, 0.2, None),
        (27.3753, 1.4, 1.71736),
        (18.5523, 5.69, 1.603),  # 5
        (55.8425, d6, None),
        (177.5974, 1.0, 1.7725),
        (10.905, 3.89, None),
        (-20.5585, 1.0, 1.603),
        (17.2901, 1.37, None),  # 10
        (22.9593, 2.5, 1.84666),
        (-2032.2015, d12, None),
        (INF, 1.5, None),
        (27.3212, 2.5, 1.6779),
        (-203.9975, 1.5, None),  # 15
        (-83.0221, 1.0, 1.60342),
        (10.5002, 4.2, 1.603),
        (-22.2095, 0.8, None),
        (-123.011, 1.0, 1.60311),
        (15.2765, 1.2, 1.80518),  # 20
        (23.578, d21, None),
        (15.5533, 4.0, 1.603),
        (-158.7039, 0.15, None),
        (29.8394, 0.93, 1.80518),
        (10.8391, 2.32, None),  # 25
        (11.3016, 4.5, 1.58913),
        (-185.6526, d27, None),
        (INF, 6.0, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5589986A/embodiment-1")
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
