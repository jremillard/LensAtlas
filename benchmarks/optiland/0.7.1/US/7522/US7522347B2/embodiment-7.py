"""Zoom lens, 8 elements, 6.32 to 18.202 mm, f/2.6 to 4.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d10, d12, d18
    1: (12.667, 2.624, 2.542, 0.367723),
    2: (6.493, 6.366, 2.437, 0.370544),
    3: (2.33, 12.953, 2.55, 0.369579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-11.8073, -0.00043618, 3.8856e-05, -1.3045e-06, 1.5738e-08),
    2: (-68.5453, 0.0012061, -2.3931e-05, 2.6541e-07, 0.0),
    3: (-77.8212, 0.00020577, 3.6533e-05, -1.6516e-06, 2.1313e-08),
    4: (-2.5494, 0.001862, -9.3264e-05, -3.0629e-06, 0.0),
    5: (-4.6926, 0.00082896, -0.00016537, 5.9244e-06, 0.0),
    12: (-1.6436, -0.00045607, 1.395e-06, 2.7378e-07, -5.72e-09),
    13: (-0.9892, -0.0021476, 6.9184e-05, -1.2423e-07, 0.0),
}  # fmt: skip


def rows(d3, d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-13.763, 0.9, 1.58313),  # 1
        (12.899, 0.411, 1.63494),
        (26.212, d3, None),
        (4.842, 1.769, 1.80139),
        (-17.622, 0.1, None),  # 5
        (INF, 0.2, None),
        (13.79, 1.13, 1.801),
        (-11.621, 0.007, 1.56384),
        (-11.621, 0.5, 1.80518),
        (3.138, d10, None),  # 10
        (-37.451, 2.39, 1.52542),
        (-5.671, d12, None),
        (-11.611, 1.0, 1.52542),
        (-10.0, 0.13, None),
        (INF, 0.4, 1.54771),  # 15
        (INF, 0.2, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522347B2/embodiment-7")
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
