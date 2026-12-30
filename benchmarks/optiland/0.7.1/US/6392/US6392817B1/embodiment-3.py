"""Zoom lens, 13 elements, 1 to 2.84 mm, f/2.88 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d22
    1: (0.13, 1.19, 0.5, 0.81, 0.3563357),
    2: (0.72, 0.6, 0.35, 0.95, 0.3590425),
    3: (1.11, 0.2, 0.39, 0.91, 0.3604327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-14.2973, -0.0632396, 0.228644, -3.08094, 32.9424, -100.656),
    17: (-23.6804, -0.00772564, 0.010765, -0.00896955, -0.155468, 0.421895),
}  # fmt: skip


def rows(d5, d10, d13, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (4.887, 0.16, 1.84666),  # 1
        (2.457, 0.83, 1.48749),
        (-27.998, 0.03, None),
        (2.132, 0.53, 1.772499),
        (8.454, d5, None),  # 5
        (15.623, 0.09, 1.834807),
        (0.683, 0.34, None),
        (-5.683, 0.08, 1.517417),
        (0.745, 0.39, 1.84666),
        (2.61, d10, None),  # 10
        (1.975, 0.23, 1.58313),
        (-2.22, 0.14, None),
        (INF, d13, None),
        (-2.373, 0.08, 1.84666),
        (1.647, 0.34, 1.696797),  # 15
        (-1.995, 0.03, None),
        (4.685, 0.29, 1.6935),
        (-2.134, d18, None),
        (INF, 0.19, 1.5168),
        (INF, 0.2, 1.55232),  # 20
        (INF, 0.12, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392817B1/embodiment-3")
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
