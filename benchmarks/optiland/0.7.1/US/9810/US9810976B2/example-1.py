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
    1: (13.506, 6.445, 16.2, 110.0, -501.0),
    2: (13.945, 4.0, 17.836, 110.369, -409.99),
    3: (13.203, 8.916, 14.5, 109.532, -666.138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-1.4162, -0.00031275, 2.148e-06, -4.7918e-09, 0.0, 0.0, 0.0),
    12: (-1.9911, -0.00025613, 2.3305e-06, -9.621e-09, 1.5979e-11, 0.0, 0.0),
    18: (-1.0, -8.9299e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (0.6743, -7.5262e-05, 1.0469e-07, -5.4544e-10, 0.0, 0.0, 0.0),
    28: (-104.8836, -1.3716e-05, 2.6918e-08, -3.8636e-11, 2.1555e-14, -6.2068e-18, 0.0),
    29: (0.0, -3.3687e-05, 4.9222e-08, -7.9903e-11, 7.8149e-14, -4.7186e-17, 1.213e-20),
    30: (-0.9865, 5.6413e-08, 3.8062e-11, -5.3064e-14, 1.7923e-17, -3.1309e-21, 2.1598e-25),
}  # fmt: skip


def rows(d19, d24, d27, d29, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 25.97, 1.51633),  # 1
        (INF, 0.0, None),
        (29.749, 9.2, 1.618),
        (-90.854, 0.2, None),
        (31.147, 8.0, 1.497),  # 5
        (-46.319, 1.2, 1.80518),
        (115.301, 0.2, None),
        (21.01, 10.5, 1.48749),
        (-18.367, 1.2, 1.90366),
        (40.142, 0.4, None),  # 10
        (22.722, 1.4, 1.58913),
        (14.117, 0.3, None),
        (19.166, 4.0, 1.48749),
        (223.258, 0.671, None),
        (INF, 3.142, None),  # 15
        (26.258, 4.6, 1.84666),
        (-52.237, 2.067, None),
        (-101.023, 1.8, 1.7432),
        (20.505, d19, None),
        (198.906, 4.2, 1.64769),  # 20
        (-105.554, 0.2, None),
        (82.236, 10.8, 1.62004),
        (-32.21, 2.0, 1.80518),
        (-127.875, d24, None),
        (47.079, 11.5, 1.58144),  # 25
        (-83.369, 2.0, 1.80518),
        (83.369, d27, None),
        (-146.264, 2.8, 1.53116),
        (35.005, d29, None),
        (-54.303, d30, "mirror"),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9810976B2/example-1")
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
