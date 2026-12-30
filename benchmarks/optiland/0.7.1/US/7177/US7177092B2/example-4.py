"""Zoom lens, 14 elements, 7.27 to 34.9 mm, f/2.4 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d12, d13, d18, d21, d24
    1: (0.48, 19.98765, 1.0146, 1.0, 4.56508, 1.0),
    2: (12.54231, 7.08603, 0.8, 5.72378, 3.94182, 3.33102),
    3: (28.34515, 1.6, 0.8, 10.17114, 6.7004, 3.40282),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -6.9623e-05, 6.0033e-07, -2.4934e-08, 2.3313e-10),
    14: (0.0, -1.7198e-05, 7.9988e-07, -5.9751e-09, 1.665e-10),
    15: (0.0, 0.00010973, 8.3923e-07, -6.8836e-09, 2.6572e-10),
}  # fmt: skip


def rows(d5, d12, d13, d18, d21, d24):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (46.1005, 2.3, 1.84666),  # 1
        (34.3761, 5.9726, 1.48749),
        (117.4565, 0.2, None),
        (63.005, 3.3423, 1.75985),
        (325.9279, d5, None),  # 5
        (59.8701, 1.7, 1.7725),
        (10.2502, 3.2639, None),
        (19.2348, 1.5, 1.48749),
        (10.5767, 5.1252, None),
        (-16.6188, 1.0, 1.497),  # 10
        (16.422, 3.487, 1.84418),
        (-4946.4187, d12, None),
        (INF, d13, None),
        (14.5337, 4.5, 1.69248),
        (-48.0115, 1.5677, None),  # 15
        (226.1916, 1.0, 1.84666),
        (11.5905, 7.116, 1.497),
        (-14.9646, d18, None),
        (21.3539, 4.2958, 1.84666),
        (-12.7046, 1.0, 1.801),  # 20
        (9.5418, d21, None),
        (10.7698, 5.5, 1.497),
        (-21.2597, 1.0, 1.84666),
        (-103.7772, d24, None),
        (INF, 1.2, 1.51633),  # 25
        (INF, 1.6, 1.54771),
        (INF, 0.8, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7177092B2/example-4")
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
