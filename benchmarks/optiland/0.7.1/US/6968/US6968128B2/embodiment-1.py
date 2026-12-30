"""Zoom lens, 7 elements, 4.49 to 8.61 mm, f/2.88 to 4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (7.57, 2.22, 2.64, 1.503394),
    2: (3.93, 2.12, 5.5, 1.500906),
    3: (2.13, 2.18, 8.2, 1.503581),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.27013, 0.00361084, 3.06032e-05, -1.41272e-06, 1.48507e-07),
    6: (0.583107, -0.00156459, -0.000201242, -2.5376e-06, 0.0),
    9: (0.0, 0.0026583, -1.66959e-05, -1.78743e-05, 1.01857e-05),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (23.917, 1.2, 1.74013),  # 1
        (2.886, 1.6, None),
        (5.281, 1.6, 1.84666),
        (9.254, d4, None),
        (INF, 0.59, None),  # 5
        (4.312, 2.0, 1.68707),
        (-13.96, 0.2, None),
        (38.775, 0.7, 1.83243),
        (4.626, d9, None),
        (21.802, 1.5, 1.48749),  # 10
        (-10.43, d11, None),
        (13.248, 1.5, 1.48749),
        (-137.542, 1.0, None),
        (INF, 2.61, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6968128B2/embodiment-1")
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
