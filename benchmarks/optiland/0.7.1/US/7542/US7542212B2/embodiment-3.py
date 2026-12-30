"""Zoom lens, 11 elements, 1 to 39.743 mm, f/1.9 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.436, 11.75, 4.028, 2.459, 1.076123),
    2: (8.208, 3.978, 2.298, 4.189, 1.083288),
    3: (11.673, 0.513, 5.606, 0.881, 1.120999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.0032982, -0.00034556, -9.824e-05, 4.9579e-06),
    14: (0.0, -0.0037751, -0.00036154, 0.00017272, -3.0961e-05),
    18: (0.0, -0.023657, 0.05894, -0.042408, 0.010809),
    19: (0.0, -0.033722, 0.099116, -0.0826, 0.024644),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (23.976, 0.513, 1.84666),  # 1
        (11.816, 2.057, 1.48749),
        (-49.732, 0.077, None),
        (10.807, 1.155, 1.7725),
        (34.265, d5, None),  # 5
        (15.823, 0.231, 1.834),
        (2.455, 1.476, None),
        (-3.933, 0.501, 1.6968),
        (3.134, 0.814, 1.84666),
        (INF, d10, None),  # 10
        (INF, 0.564, None),
        (2.559, 1.282, 1.5247),
        (2.635, d13, None),
        (4.321, 0.941, 1.58313),
        (INF, 0.231, 1.84666),  # 15
        (4.944, 0.884, 1.6968),
        (-6.198, d17, None),
        (7.679, 0.513, 1.5247),
        (7.504, 0.513, None),
        (INF, 0.798, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542212B2/embodiment-3")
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
