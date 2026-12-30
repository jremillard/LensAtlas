"""Zoom lens, 12 elements, 6.541 to 26.165 mm, f/3.81 to 5.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.33  # no value depends on it

POSITIONS = {  # d6, d11, d17, d22, d28
    1: (0.9, 8.355, 9.044, 2.682, 0.613725),
    2: (5.083, 4.172, 4.662, 7.064, 0.531883),
    3: (7.755, 1.5, 3.755, 7.971, 0.562277),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 8.576077e-06, 9.786148e-07, 1.66835e-08, 0.0),
    6: (-1.0, 3.972342e-05, 1.767054e-06, -1.218841e-08, 0.0),
    7: (-0.59723, 0.001372863, -0.0001340997, 1.590211e-05, -6.648233e-07),
    8: (-0.23739, 0.0006830944, -0.0002036574, 3.301372e-05, -1.631e-06),
    13: (-0.05733, -0.0002379939, 0.0, 0.0, 0.0),
    14: (-1.0, -8.239195e-05, 0.0, 0.0, 0.0),
    18: (0.85024, -0.0006550695, -1.215594e-06, -1.02026e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d17, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (109.968, 0.6, 1.944509),  # 1
        (16.727, 1.09, None),
        (INF, 7.6, 1.834001),
        (INF, 0.2, None),
        (10.794, 2.02, 1.715376),  # 5
        (-27.343, d6, None),
        (-9.003, 0.6, 1.851348),
        (5.411, 0.41, None),
        (9.614, 0.45, 1.502411),
        (5.547, 1.21, 1.945945),  # 10
        (14.418, d11, None),
        (INF, 0.3, None),
        (8.085, 1.41, 1.843155),
        (-29.789, 0.1, None),
        (5.233, 1.17, 1.545552),  # 15
        (-32.993, 0.4, 1.909583),
        (4.806, d17, None),
        (6.647, 2.14, 1.611207),
        (-18.265, 0.12, None),
        (8.943, 2.23, 1.495721),  # 20
        (-6.143, 0.58, 1.891174),
        (6.041, d22, None),
        (-29.015, 1.75, 1.538944),
        (-7.563, 0.21, None),
        (INF, 0.3, 1.516798),  # 25
        (INF, 0.3, None),
        (INF, 0.5, 1.516798),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8896942B2/embodiment-1")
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
