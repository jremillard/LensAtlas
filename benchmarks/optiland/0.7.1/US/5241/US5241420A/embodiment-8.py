"""Zoom lens, 17 elements, 36 to 131.5 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d22, d30, d34
    1: (0.676, 17.601, 8.849, 9.098, 38.001017),
    2: (13.215, 8.776, 3.821, 22.26, 38.907241),
    3: (26.396, 1.37, 0.461, 27.431, 42.300858),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 6.9182e-06, 1.4743e-08, 4.6809e-10, -8.2329e-12, 3.1735e-14),
}  # fmt: skip


def rows(d5, d15, d22, d30, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (76.1754, 1.5, 1.80518),  # 1
        (43.214, 5.65, 1.60311),
        (1040.67, 0.14, None),
        (34.5606, 3.7, 1.48749),
        (74.8048, d5, None),  # 5
        (39.6311, 0.9906, 1.7725),
        (14.2966, 5.4894, None),
        (-140.2604, 1.0, 1.7725),
        (43.5522, 0.2161, None),
        (24.1347, 3.382, 1.84666),  # 10
        (-133.317, 1.1813, None),
        (-35.8078, 1.1421, 1.7725),
        (-1314.568, 0.4611, None),
        (-76.1812, 0.9953, 1.56883),
        (83.8345, d15, None),  # 15
        (INF, 1.0994, None),
        (43.09, 2.4154, 1.713),
        (-79.6829, 0.0796, None),
        (42.9463, 2.449, 1.50378),
        (-59.8975, 0.479, None),  # 20
        (-31.3533, 1.2574, 1.80518),
        (293.6913, d22, None),
        (53.8701, 2.4878, 1.74),
        (-74.2982, 0.3919, None),
        (53.997, 1.9863, 1.80518),  # 25
        (20.8593, 2.1653, None),
        (-2370.0809, 2.3787, 1.48749),
        (-34.2604, 0.2693, None),
        (19.4728, 2.6341, 1.53996),
        (21.6198, d30, None),  # 30
        (62.845, 3.279, 1.62004),
        (-573.3112, 1.2338, None),
        (-56.894, 1.8332, 1.8061),
        (-819.8327, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241420A/embodiment-8")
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
