"""Zoom lens, 18 elements, 36 to 195 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d23, d32, d34
    1: (0.55, 20.201, 5.3, 2.0, 41.719176),
    2: (20.852, 11.632, 2.0, 5.3, 51.28637),
    3: (37.029, 2.0, 1.5, 5.8, 62.91311),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, -4.4923e-05, 6.4353e-08, -3.3889e-09, 4.6696e-11, -2.341e-13),
}  # fmt: skip


def rows(d5, d14, d23, d32, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (85.463, 2.0, 1.84666),  # 1
        (51.495, 8.0, 1.58913),
        (536.311, 0.15, None),
        (45.631, 6.5, 1.5168),
        (177.943, d5, None),  # 5
        (76.313, 1.2, 1.85),
        (17.0, 5.2, None),
        (-178.894, 2.5, 1.80518),
        (-35.0, 1.2, 1.7725),
        (46.085, 1.5, None),  # 10
        (24.826, 3.0, 1.76182),
        (-303.936, 2.3, None),
        (-30.895, 1.2, 1.7545),
        (112.326, d14, None),
        (INF, 1.25, None),  # 15
        (40.665, 2.5, 1.5168),
        (610.571, 0.1, None),
        (39.382, 3.0, 1.51823),
        (-126.133, 0.15, None),
        (49.872, 2.8, 1.5168),  # 20
        (-96.818, 2.5, None),
        (-31.491, 1.2, 1.84666),
        (-430.697, d23, None),
        (48.45, 2.8, 1.51823),
        (-51.722, 0.15, None),  # 25
        (90.679, 3.0, 1.51823),
        (-40.658, 3.75, None),
        (-85.0, 0.035, 1.5179),
        (-80.0, 1.4, 1.85),
        (28.212, 1.2, None),  # 30
        (45.371, 3.0, 1.67339),
        (-213.74, d32, None),
        (-47.33, 1.88, 1.67),
        (-293.932, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5185678A/embodiment-2")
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
