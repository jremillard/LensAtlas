"""Zoom projection lens, 11 elements, 15.95 to 30.74 mm, f/2.29 to 3.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d7, d9, d20, d22
    1: (1.09, 24.45, 34.0, 0.5088446),
    2: (1.22, 10.69, 43.01, 0.4850549),
    3: (1.28, 0.79, 55.6, 0.4894594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.17885, 3.69525e-05, -5.88725e-08, 8.80553e-10, -4.85018e-12, 1.57448e-14),
    15: (-0.305301, 3.47956e-05, 3.64227e-08, -8.13802e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (51.869, 2.0, 1.8061),  # 1
        (14.44, 6.85, None),
        (-35.563, 4.5, 1.6968),
        (44.248, 3.7, 1.7552),
        (-45.293, 2.52, None),  # 5
        (-13.151, 1.4, 1.8042),
        (-24.32, d7, None),
        (-914.626, 2.92, 1.51742),
        (-28.292, d9, None),
        (21.496, 6.0, 1.497),  # 10
        (-57.831, 1.0, None),
        (151.81, 1.8, 1.497),
        (848.464, 4.14, None),
        (-27.213, 1.8, 1.80139),
        (-59.437, 4.5, None),  # 15
        (-342.807, 3.94, 1.54072),
        (-22.322, 0.2, None),
        (-138.444, 1.4, 1.801),
        (20.809, 6.74, 1.48749),
        (-29.356, d20, None),  # 20
        (INF, 3.0, 1.48745),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548379B2/table-3")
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
