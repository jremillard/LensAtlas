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

POSITIONS = {  # d23, d25, d29, d34
    1: (2.579, 6.813, 12.151, -600.0),
    2: (1.5, 6.782, 13.261, -476.47),
    3: (3.678, 6.866, 11.0, -785.931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (41.7552, -3.115e-05, 4.744e-07, -2.7695e-09, 1.1259e-11, -1.9427e-14, 0.0),
    13: (5.0559, -1.7738e-05, 4.6868e-07, -3.0405e-09, 1.1757e-11, -2.5631e-14, 0.0),
    28: (0.0, -1.8992e-05, 2.1986e-08, -3.8853e-12, -4.0246e-15, 0.0, 0.0),
    29: (0.0, -2.2802e-05, 2.2365e-08, -7.5936e-12, 0.0, 0.0, 0.0),
    32: (3.286, 2.406e-06, 3.9245e-09, 4.4949e-12, -1.3592e-14, 7.5488e-18, 0.0),
    33: (-1.0, -1.0274e-05, 1.6113e-08, -1.7475e-11, 1.4398e-14, -1.0369e-17, 3.8391e-21),
    34: (-1.0, 1.5584e-08, -2.7437e-11, 2.7366e-15, -4.9253e-19, 3.8224e-23, -2.0614e-27),
}  # fmt: skip


def rows(d23, d25, d29, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 27.908, 1.51633),  # 1
        (INF, 0.0, None),
        (39.984, 7.2, 1.497),
        (-256.956, 0.2, None),
        (36.736, 7.8, 1.497),  # 5
        (-143.091, 0.2, None),
        (30.059, 9.2, 1.48749),
        (-35.819, 1.2, 1.90366),
        (26.069, 0.1, None),
        (17.177, 7.5, 1.48749),  # 10
        (-343.444, 0.1, None),
        (122.605, 1.6, 1.7432),
        (30.892, 0.1, None),
        (18.654, 8.0, 1.53172),
        (-16.479, 1.2, 1.79952),  # 15
        (35.2, 4.0, None),
        (INF, 2.948, None),
        (172.3, 4.2, 1.76182),
        (-28.583, 5.164, None),
        (63.999, 1.4, 1.79952),  # 20
        (38.677, 24.618, None),
        (65.57, 8.5, 1.58913),
        (-844.941, d23, None),
        (97.751, 9.0, 1.6968),
        (-125.923, d25, None),  # 25
        (-78.557, 2.5, 1.80518),
        (-411.47, 8.083, None),
        (-70.27, 3.5, 1.53116),
        (316.685, d29, None),
        (-78.342, 2.8, 1.80518),  # 30
        (-285.36, 2.0, None),
        (-80.937, 3.5, 1.53116),
        (118.799, 118.535, None),
        (-63.897, d34, "mirror"),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9671598B2/example-2")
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
