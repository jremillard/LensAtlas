"""Zoom lens, 12 elements, 36.2 to 102 mm, f/4.1 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d22
    1: (2.9, 12.425, 9.100702),
    2: (9.218, 6.624, 25.34821),
    3: (20.503, 1.208, 42.05449),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 7.5563e-05, -6.7184e-07, 3.0595e-08, -3.9646e-10, 2.2223e-12),
}  # fmt: skip


def rows(d6, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (59.175, 1.2, 1.84666),  # 1
        (35.211, 0.7, None),
        (31.001, 4.4, 1.5168),
        (-254.477, 0.15, None),
        (33.034, 2.0, 1.5168),  # 5
        (69.592, d6, None),
        (-24.515, 2.0, 1.7557),
        (-16.555, 1.1, 1.7725),
        (13.88, 1.566, None),
        (56.612, 1.7, 1.75),  # 10
        (-30.29, 5.322, None),
        (21.6, 2.6, 1.5168),
        (-31.062, 0.938, None),
        (75.649, 1.6, 1.84666),
        (16.878, 0.3, None),  # 15
        (22.445, 3.0, 1.51728),
        (-16.404, d17, None),
        (-62.637, 2.9, 1.5834),
        (-25.772, 3.608, None),
        (-10.929, 1.3, 1.7725),  # 20
        (76.447, 3.6, 1.67339),
        (-71.748, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-11")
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
