"""Projection system with a curved mirror, 16 lenses, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.21  # no value depends on it
DISTANCE = 9.4  # of the object

POSITIONS = {  # d23, d25, d27, d29, d34
    1: (4.755, 4.352, 9.441, 9.605, -600.0),
    2: (3.0, 4.525, 9.999, 10.637, -477.149),
    3: (7.484, 4.077, 8.6, 8.0, -965.647),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (8.491, 2.381e-05, -2.7617e-08, 7.3583e-11, -1.6253e-12, 0.0, 0.0),
    28: (0.0, -2.2316e-05, 2.2734e-08, -4.5621e-13, -3.2241e-15, 0.0, 0.0),
    29: (0.0, -2.7067e-05, 2.7682e-08, -1.3421e-11, 4.8281e-15, 0.0, 0.0),
    32: (3.286, 7.8719e-06, 7.6243e-09, -1.773e-11, 1.183e-14, -3.5862e-18, 0.0),
    33: (-1.0, -4.1533e-06, 1.402e-08, -1.4527e-11, 3.9283e-15, 6.4862e-19, -4.7423e-22),
    34: (-1.0, 2.152e-08, -1.6548e-11, -3.9293e-15, 1.1016e-18, -1.6702e-22, 8.8464e-27),
}  # fmt: skip


def rows(d23, d25, d27, d29, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 27.908, 1.51633),  # 1
        (INF, 0.0, None),
        (37.352, 8.37, 1.497),
        (-188.886, 0.2, None),
        (40.133, 7.8, 1.497),  # 5
        (-107.927, 0.2, None),
        (39.972, 9.6, 1.51633),
        (-27.269, 1.2, 1.90366),
        (45.185, 0.2, None),
        (20.231, 6.8, 1.51633),  # 10
        (-50.619, 1.6, 1.854),
        (44.398, 1.0, None),
        (26.711, 6.4, 1.54814),
        (-27.369, 0.993, None),
        (-52.197, 1.2, 1.7859),  # 15
        (31.38, 4.0, None),
        (INF, 5.983, None),
        (154.166, 4.6, 1.76182),
        (-33.612, 4.417, None),
        (84.073, 1.4, 1.79952),  # 20
        (39.701, 23.679, None),
        (52.874, 9.003, 1.58913),
        (-1797.154, d23, None),
        (503.924, 8.0, 1.6516),
        (-74.678, d25, None),  # 25
        (-54.448, 2.5, 1.80518),
        (-125.972, d27, None),
        (-68.996, 3.5, 1.53116),
        (199.971, d29, None),
        (-124.398, 2.8, 1.80518),  # 30
        (-2228.264, 2.0, None),
        (-95.654, 3.5, 1.53116),
        (139.37, 116.0, None),
        (-61.338, d34, "mirror"),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645483B2/example-1")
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
