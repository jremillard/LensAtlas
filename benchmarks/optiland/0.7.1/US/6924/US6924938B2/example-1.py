"""Zoom lens, 11 elements, 5.902 to 17.707 mm, f/3.37 to 4.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.0, 7.68, 7.877, 0.999501),
    2: (2.377, 2.188, 13.362, 0.999447),
    3: (12.868, 1.002, 14.538, 0.99917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.73185, 0.000143332, -3.9666e-06, 1.1338e-07, -1.45326e-09),
    12: (-3.57231, -0.000564058, -1.78799e-05, 2.2616e-06, -2.09146e-07),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (52.282, 1.0, 1.84666),  # 1
        (28.671, 2.898, 1.48749),
        (174.021, 0.1, None),
        (24.552, 2.568, 1.72916),
        (99.447, d5, None),  # 5
        (17.989, 0.8, 1.883),
        (4.91, 4.778, None),
        (-9.828, 0.8, 1.58313),
        (7.598, 1.483, 1.80518),
        (1630.729, d10, None),  # 10
        (INF, 0.1, None),
        (10.68, 3.012, 1.5168),
        (-8.429, 1.837, None),
        (41.562, 0.8, 1.84666),
        (13.393, 2.091, 1.7495),  # 15
        (-3.828, 0.8, 1.68893),
        (5.954, 0.991, None),
        (8.271, 2.061, 1.497),
        (-13.509, d19, None),
        (INF, 1.98, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-1")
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
