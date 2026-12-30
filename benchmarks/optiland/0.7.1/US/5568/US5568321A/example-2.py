"""Zoom lens, 13 elements, 36.3 to 194 mm, f/5.7 to 7.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24
    1: (1.5, 19.92, 9.94, 42.563059),
    2: (36.52, 1.12, 1.28, 61.98926),
}

ASPHERES = {  # surface: K, A4, A6, A8
    22: (0.0, -1.72934e-05, -7.18919e-08, 1.5462e-10),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (112.255, 2.2, 1.84666),  # 1
        (51.664, 5.63, 1.6516),
        (-313.772, 0.1, None),
        (40.355, 3.01, 1.6968),
        (76.758, d5, None),  # 5
        (98.687, 1.2, 1.804),
        (14.053, 3.4, None),
        (-72.027, 1.15, 1.83481),
        (38.071, 0.15, None),
        (21.833, 3.19, 1.84666),  # 10
        (-67.034, 0.73, None),
        (-27.761, 1.15, 1.7725),
        (222.103, d13, None),
        (INF, 0.5, None),
        (35.788, 2.23, 1.618),  # 15
        (-68.632, 0.15, None),
        (24.908, 6.1, 1.48749),
        (-23.291, 2.02, 1.85805),
        (425.365, d19, None),
        (-262.155, 2.63, 1.6968),  # 20
        (-29.007, 6.58, None),
        (-54.9109, 4.5, 1.53256),
        (-11.79, 1.8, 1.7432),
        (-80.96, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5568321A/example-2")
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
print(json.dumps(out))
