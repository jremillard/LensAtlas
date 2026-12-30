"""Zoom lens, 11 elements, 5.025 to 14.591 mm, f/2.86 to 3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d10, d11, d14, d19, d23
    1: (13.09065, 1.08532, 1.4983, 6.25187, 2.98313, 0.9988),
    2: (6.92383, 7.23276, 1.58181, 7.19284, 1.97062, 0.99552),
    3: (1.49503, 12.68085, 8.24855, 1.29853, 1.18651, 0.99868),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00037982, -4.3853e-07, 5.6902e-09),
    3: (0.0, -0.00013553, -3.6036e-07, 2.4619e-09),
    8: (0.0, -2.3232e-06, 7.9862e-08, 2.5004e-08),
    17: (0.0, -8.274e-05, -2.7423e-05, 9.8465e-08),
}  # fmt: skip


def rows(d5, d10, d11, d14, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-10.5132, 10.8, 1.5254),  # 1
        (INF, 0.5, None),
        (534.146, 0.7, 1.7432),
        (9.0, 2.2, 1.84666),
        (25.4736, d5, None),  # 5
        (-26.2943, 1.5631, 1.72916),
        (-11.3423, 0.15, None),
        (9.2254, 2.4901, 1.58313),
        (-14.702, 0.7, 1.84666),
        (83.9613, d10, None),  # 10
        (INF, d11, None),
        (-9.216, 0.7, 1.51742),
        (6.5013, 1.4, 1.7725),
        (33.6122, d14, None),
        (-79.6503, 1.5971, 1.72916),  # 15
        (-12.6716, 0.15, None),
        (9.645, 2.4915, 1.58313),
        (-21.2876, 0.7, 1.84666),
        (2346.3639, d19, None),
        (INF, 1.2231, 1.54771),  # 20
        (INF, 0.6795, None),
        (INF, 0.5096, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985301B2/embodiment-5")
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
