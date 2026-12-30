"""Zoom lens, 8 elements, 9.2693 to 26.176 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d23
    1: (0.6, 0.539, 16.482, 0.2472819),
    2: (9.255, 1.153, 7.212, 0.2477558),
    3: (16.289, 0.5, 0.832, 0.2474061),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -0.00011023, -3.3203e-07, -1.7349e-07, 6.7607e-09),
}  # fmt: skip


def rows(d4, d8, d10, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (23.8134, 1.2, 1.84666),  # 1
        (18.9173, 0.57, None),
        (20.3588, 6.3, 1.6968),
        (196.7158, d4, None),
        (37.8635, 0.9, 1.6968),  # 5
        (8.9014, 3.5, None),
        (-18.1128, 1.0, 1.6968),
        (31.0344, d8, None),
        (22.2426, 2.0, 1.84666),
        (-86.4801, d10, None),  # 10
        (INF, 1.5, None),
        (15.9985, 3.2821, 1.834),
        (-15.0641, 0.31, None),
        (-10.8645, 1.8819, 1.84666),
        (16.4371, 2.244, None),  # 15
        (32.8914, 4.0, 1.7725),
        (-10.6783, 1.0, None),
        (INF, 12.0, 1.51633),
        (INF, 0.3, None),
        (INF, 6.0, 1.54771),  # 20
        (INF, 2.5, None),
        (INF, 1.0, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-8")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
