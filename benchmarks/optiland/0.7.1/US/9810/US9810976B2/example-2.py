"""Projection system with a curved mirror, 15 lenses, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.19  # no value depends on it
DISTANCE = 9.5  # of the object

POSITIONS = {  # d19, d24, d27, d29, d30
    1: (11.78, 8.016, 18.2, 113.0, -501.0),
    2: (12.132, 4.0, 21.454, 113.41, -408.855),
    3: (11.42, 12.553, 14.5, 112.523, -665.888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-0.224, -0.00027796, 1.8104e-06, -3.7963e-09, 0.0, 0.0, 0.0),
    12: (-2.5184, -0.00018785, 1.7541e-06, -6.753e-09, 1.1439e-11, 0.0, 0.0),
    18: (-1.0, -9e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (0.2425, -6.1991e-05, 1.2108e-07, -3.1167e-10, 0.0, 0.0, 0.0),
    28: (-90.0, 1.7601e-06, -7.2288e-10, 6.5613e-12, -1.2369e-14, 6.6559e-18, 0.0),
    29: (0.0, -2.1539e-05, 2.1299e-08, -2.5888e-11, 1.8274e-14, -9.2287e-18, 1.4615e-21),
    30: (-1.0313, 4.2586e-08, 5.7313e-11, -6.5033e-14, 2.1447e-17, -3.6118e-21, 2.4248e-25),
}  # fmt: skip


def rows(d19, d24, d27, d29, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 25.97, 1.51633),  # 1
        (INF, 0.0, None),
        (34.367, 9.2, 1.618),
        (-71.54, 0.2, None),
        (29.406, 8.0, 1.48749),  # 5
        (-66.556, 1.2, 1.80518),
        (79.741, 0.2, None),
        (20.625, 10.5, 1.48749),
        (-19.048, 1.2, 1.90366),
        (36.555, 0.4, None),  # 10
        (20.515, 1.4, 1.58913),
        (13.882, 0.3, None),
        (19.471, 4.0, 1.48749),
        (-800.0, 0.451, None),
        (INF, 2.385, None),  # 15
        (26.46, 4.6, 1.84666),
        (-56.596, 2.599, None),
        (-75.346, 1.8, 1.7432),
        (21.259, d19, None),
        (267.72, 2.0, 1.80518),  # 20
        (39.846, 10.8, 1.62004),
        (-69.505, 0.2, None),
        (82.085, 5.8, 1.64769),
        (-242.91, d24, None),
        (56.357, 10.5, 1.58144),  # 25
        (-93.383, 2.0, 1.80518),
        (93.383, d27, None),
        (-311.142, 2.8, 1.53116),
        (33.733, d29, None),
        (-53.857, d30, "mirror"),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9810976B2/example-2")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
