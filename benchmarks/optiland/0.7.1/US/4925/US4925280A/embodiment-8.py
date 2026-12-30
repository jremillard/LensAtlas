"""Zoom lens, 6 elements, 9 to 54 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d7, d8, d12
    1: (3.0, 36.707, 13.35, 27.15887),
    2: (23.279, 16.428, 10.657, 29.85191),
    3: (39.443, 0.264, 11.5, 29.00883),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 4.089e-05, 1.264e-06, -2.2334e-08),
    6: (0.0, 8.4542e-05, 1.1221e-06, -3.1179e-09),
    12: (0.0, 6.7994e-05, -3.142e-07, 1.4652e-08),
}  # fmt: skip


def rows(d3, d7, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (32.7173, 2.0, 1.80518),  # 1
        (20.8402, 8.2852, 1.60562),
        (408.8852, d3, None),
        (-38.959, 0.9992, 1.883),
        (11.8044, 4.0, None),  # 5
        (-32.6605, 2.498, 1.84666),
        (-17.3734, d7, None),
        (INF, d8, None),
        (25.3584, 1.0008, 1.84666),
        (13.5803, 0.5684, None),  # 10
        (12.3385, 7.2817, 1.60311),
        (-22.1828, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4925280A/embodiment-8")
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
