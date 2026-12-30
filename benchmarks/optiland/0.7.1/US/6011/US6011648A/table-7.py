"""Zoom lens, 3 elements, 36 to 58.5 mm, f/5.8 to 9.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (14.798, 13.692218),
    2: (11.379, 24.529767),
    3: (8.7, 38.330583),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00078927, 1.1393e-06, -1.4705e-07, -1.089e-10, 4.7116e-11, -1.9103e-11),
    2: (0.0, -0.00055901, 4.5074e-06, 4.1561e-08, -4.7538e-10, -1.0504e-10, 0.0),
    6: (0.0, 0.0004771, -1.1552e-05, 4.0407e-07, -1.4217e-08, 2.3489e-10, -1.3333e-12),
    7: (0.0, 0.0002787, -4.2449e-06, 3.7276e-10, 2.0256e-10, 1.6134e-12, -1.7528e-14),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (16.867, 1.6, 1.62017),  # 1
        (9.598, 3.2, None),
        (-120.44, 3.41, 1.5251),
        (-7.911, 1.533, None),
        (INF, d5, None),  # 5
        (-11.896, 1.0, 1.5251),
        (-130.746, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6011648A/table-7")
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
