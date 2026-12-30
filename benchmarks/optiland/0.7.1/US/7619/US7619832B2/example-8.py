"""Zoom lens, 6 elements, 6.54 to 11.78 mm, f/3.55 to 4.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d12, d14
    1: (8.03, 5.0, 3.702467),
    2: (2.74, 7.37, 3.699578),
    3: (0.98, 8.79, 3.697423),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.636822, -7.06419e-05, -6.56359e-06, 1.58657e-07, 5.20652e-10),
    7: (-0.112637, 0.000320201, 0.00046114, -0.00012542, 1.74047e-05),
    8: (1.18881, 0.00234714, 0.00021046, -4.0398e-05, 1.65917e-05),
}  # fmt: skip


def rows(d5, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-152.692, 1.0, 1.6968),  # 1
        (46.6, 14.08, None),
        (-10.328, 1.4, 1.84666),
        (-8.641, 0.7, 1.48749),
        (42.143, d5, None),  # 5
        (INF, 0.3, None),
        (4.336, 2.2, 1.7432),
        (-13.726, 0.3, None),
        (-8.245, 0.6, 1.69895),
        (4.277, 0.24, None),  # 10
        (7.72, 1.7, 1.60311),
        (-16.517, d12, None),
        (INF, 1.25, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619832B2/example-8")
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
