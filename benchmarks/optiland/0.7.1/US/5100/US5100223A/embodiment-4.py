"""Video lens, 9 elements, 5.968 to 36.103 mm, f/1.45 to 1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d17
    1: (1.0, 15.894, 8.161, 2.019, 0.6163858),
    2: (10.58, 6.314, 5.942, 4.238, 0.6113184),
    3: (13.914, 2.98, 7.521, 2.658, 0.6009716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-20.73, 7.483e-05, -1.188e-07, 2.112e-08, -3.638e-10),
    15: (2.509, 0.0001085, 5.003e-07, -7.835e-08, 1.158e-09),
}  # fmt: skip


def rows(d5, d10, d12, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (42.958, 0.9, 1.80518),  # 1
        (20.407, 4.8, 1.58913),
        (-62.676, 0.2, None),
        (15.802, 2.2, 1.58913),
        (30.976, d5, None),  # 5
        (28.571, 0.7, 1.58913),
        (6.012, 2.9, None),
        (-8.314, 0.7, 1.66672),
        (7.421, 2.4, 1.80518),
        (118.398, d10, None),  # 10
        (15.271, 2.6, 1.60311),
        (-53.777, d12, None),
        (14.368, 0.7, 1.80518),
        (6.282, 4.9, 1.6779),
        (-23.114, d15, None),  # 15
        (INF, 8.0, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5100223A/embodiment-4")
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
