"""Zoom lens, 12 elements, 11.02 to 33.07 mm, f/2.82 to 3.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.55  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d22
    1: (1.0, 17.83, 7.75, 0.0, 13.43833),
    2: (16.46, 2.37, 3.36, 4.39, 13.44285),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (2.8486355, -5.617542e-05, -1.255617e-06, 2.810235e-08, -2.853359e-10),
    19: (-0.9237963, -3.227885e-05, 2.371482e-07, -1.28565e-08, 1.880998e-10),
}  # fmt: skip


def rows(d5, d10, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (152.259, 1.5, 1.834),  # 1
        (27.452, 6.54, 1.5168),
        (-103.92, 0.73, None),
        (24.812, 3.63, 1.71299),
        (104.425, d5, None),  # 5
        (167.565, 1.0, 1.834),
        (11.103, 2.89, None),
        (-27.301, 2.0, 1.51823),
        (12.827, 2.75, 1.84665),
        (57.252, d10, None),  # 10
        (INF, 1.5, None),
        (18.8679, 2.0, 1.8061),
        (-78.097, 1.2, None),
        (-26.432, 2.3, 1.59551),
        (72.996, d15, None),  # 15
        (-38.436, 0.7, 1.84665),
        (27.541, 2.65, 1.71299),
        (-23.174, 0.15, None),
        (27.4725, 2.02, 1.5938),
        (-36.652, d20, None),  # 20
        (INF, 13.9, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124983A/embodiment-3")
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
out["fg2"] = None  # this program cannot calculate it
out["fg3"] = None  # this program cannot calculate it
out["fg4"] = None  # this program cannot calculate it
print(json.dumps(out))
