"""Zoom lens, 10 elements, 8.08 to 44.8 mm, f/2.88 to 3.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (1.03, 19.375, 9.029, 16.476, -0.0002478117),
    2: (11.699, 8.707, 5.297, 20.208, -0.0004723709),
    3: (18.727, 1.678, 4.926, 20.579, -0.0003001645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.2257538234, -3.154268352e-05, -6.214297832e-07, 3.820617076e-08, -1.057579273e-09),
    18: (-0.2942010207, 4.98474171e-05, -1.395366239e-06, 1.254094025e-08, -9.724176338e-10),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (67.0393, 1.5, 1.84666),  # 1
        (32.165, 6.47, 1.62041),
        (-274.0495, 0.13, None),
        (27.9582, 4.2, 1.713),
        (93.879, d5, None),  # 5
        (INF, 1.0, 1.883),
        (8.7967, 3.633, None),
        (-22.0199, 1.66, 1.48749),
        (10.589, 2.93, 1.84666),
        (36.9291, d10, None),  # 10
        (INF, 1.125, None),
        (16.5772, 1.95, 1.5176),
        (INF, d13, None),
        (12.1536, 1.8, 1.84666),
        (7.041, 3.5, 1.48749),  # 15
        (-24.6606, 1.087, None),
        (-7.0389, 1.85, 1.5176),
        (-6.7477, d18, None),
        (INF, 1.2, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317272B1/embodiment-1")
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
