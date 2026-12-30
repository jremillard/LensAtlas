"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.52 to 5.91. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d14, d18
    1: (24.94, 2.48, 1.55, 1.003719),
    2: (6.22, 11.53, 3.38, 1.006885),
    3: (1.2, 26.73, 4.84, 1.005475),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00021674, 1.3768e-06, -1.2739e-07, 1.0989e-09),
    6: (-14.9562, 0.00073613, -1.6406e-05, 5.4791e-07, 8.5828e-09),
    7: (-0.1019, 0.00011101, 5.5106e-06, -9.8595e-08, 2.2222e-08),
    13: (0.0, -0.00108, 5.1316e-05, -1.1275e-06, 2.28e-08),
    14: (0.0, -0.0014693, 8.1671e-05, -2.2999e-06, 4.6265e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-76.8654, 1.1, 1.768),  # 1
        (7.4108, 2.5, None),
        (14.0757, 2.1293, 1.84666),
        (41.4176, d4, None),
        (INF, 0.8, None),  # 5
        (13.799, 1.75, 1.6935),
        (-50.2826, 0.1, None),
        (6.7747, 2.45, 1.48749),
        (24.2442, 2.9616, 1.84666),
        (4.9991, 3.0, None),  # 10
        (12.4312, 2.9, 1.8061),
        (27.2223, d12, None),
        (24.1955, 2.4802, 1.58313),
        (-54.5901, d14, None),
        (INF, 0.95, 1.54771),  # 15
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110187B2/embodiment-6")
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
