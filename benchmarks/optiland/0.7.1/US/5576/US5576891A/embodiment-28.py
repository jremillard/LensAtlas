"""Zoom lens, 7 elements, 39.137 to 101.838 mm, f/4.6 to 8.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.92, 7.001396),
    2: (7.63, 30.711969),
    3: (2.5, 68.891238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (11.23828, -2.90313e-05, 0.0, 0.0, -1.01875e-12),
    10: (0.39653, -6.06292e-06, -1.33434e-07, 9.64736e-10, -6.83045e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (13.612, 2.18, 1.56732),  # 1
        (23.137, 1.98, None),
        (-17.968, 1.5, 1.835),
        (13.65, 4.75, 1.58913),
        (-22.258, 0.21, None),  # 5
        (43.816, 3.5, 1.58313),
        (-18.685, 0.5, None),
        (INF, d8, None),
        (-82.39, 3.4, 1.70154),
        (-19.288, 2.28, None),  # 10
        (-14.044, 1.5, 1.7433),
        (-353.57, 3.15, None),
        (-19.282, 1.8, 1.5168),
        (-42.958, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-28")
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
