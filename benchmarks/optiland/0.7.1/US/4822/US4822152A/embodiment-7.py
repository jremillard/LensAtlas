"""Zoom lens, 12 elements, 39.946 to 102.429 mm, f/4.66 to 6.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20, d24
    1: (2.256, 11.539, 17.353, 11.61446),
    2: (6.806, 6.989, 9.944, 29.41109),
    3: (10.995, 2.8, 3.935, 55.25321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -7.5814e-07, -3.655e-08, 3.5896e-10, -1.6527e-12),
}  # fmt: skip


def rows(d6, d11, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (348.7211, 1.5, 1.84666),  # 1
        (48.5588, 0.88, None),
        (167.0763, 3.57, 1.6968),
        (-189.4483, 0.2, None),
        (29.562, 4.5, 1.53358),  # 5
        (-170.1935, d6, None),
        (-51.6606, 1.3, 1.7725),
        (18.5047, 2.85, 1.80518),
        (159.0754, 1.9, None),
        (-50.8129, 1.3, 1.72916),  # 10
        (642.0467, d11, None),
        (INF, 1.9126, None),
        (163.0487, 2.5985, 1.6393),
        (-28.6154, 0.1624, None),
        (20.1618, 3.432, 1.56873),  # 15
        (-77.5756, 1.15, None),
        (-24.5784, 1.6178, 1.80518),
        (37.0934, 2.3623, None),
        (1004.5794, 3.2322, 1.56444),
        (-18.5727, d20, None),  # 20
        (-45.8923, 3.65, 1.7847),
        (-20.318, 2.6559, None),
        (-16.0969, 1.6014, 1.7859),
        (421.4819, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4822152A/embodiment-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
