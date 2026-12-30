"""Zoom lens, 10 elements, 5.004 to 14.597 mm, f/3.42 to 3.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d8, d11, d14, d17, d21
    1: (12.3182, 1.09847, 1.3136, 3.68833, 2.8137, 0.99944),
    2: (6.61904, 6.80291, 0.90201, 5.19173, 1.71467, 0.99909),
    3: (0.79834, 12.61844, 5.31957, 1.29887, 1.1972, 0.99924),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00037457, -1.2302e-06, 7.3582e-09),
    3: (0.0, -0.00013553, -3.6036e-07, 2.4619e-09),
    6: (0.0, -0.00014252, -1.7992e-07, 2.8885e-08),
    17: (0.0, 0.00091963, 9.8963e-06, 1.0206e-06),
}  # fmt: skip


def rows(d5, d8, d11, d14, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-11.2867, 10.8, 1.5254),  # 1
        (INF, 0.5, None),
        (-138.3425, 0.7, 1.7432),
        (9.3244, 2.2, 1.84666),
        (19.9906, d5, None),  # 5
        (12.244, 3.4909, 1.6935),
        (-6.8764, 0.7, 1.84666),
        (-13.6579, d8, None),
        (INF, 1.0, None),
        (-15.8713, 1.2, 1.6935),  # 10
        (-10.2172, d11, None),
        (-7.4432, 0.7, 1.51742),
        (5.0239, 1.4, 1.7725),
        (13.7792, d14, None),
        (9.7921, 0.7, 1.84666),  # 15
        (5.5694, 3.3, 1.6935),
        (-18.3733, d17, None),
        (INF, 1.2231, 1.54771),
        (INF, 0.6795, None),
        (INF, 0.5096, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985301B2/embodiment-3")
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
