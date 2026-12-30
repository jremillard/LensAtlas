"""Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (5.292, 17.086, 29.044393),
    2: (15.167, 7.211, 53.134285),
    3: (21.378, 1.0, 75.923906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.8332e-05, 7.8074e-08, -5.0818e-09, 6.3173e-11, -3.2902e-13),
    12: (0.0, -9.7551e-06, 1.0049e-07, 2.0604e-09, -2.6332e-11, 2.5959e-13),
    15: (0.0, -3.4091e-05, 3.5339e-07, -8.1651e-09, 1.354e-10, -8.0298e-13),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (24.719, 7.0, 1.6935),  # 1
        (-146.346, 1.18, None),
        (-117.052, 1.98, 1.80741),
        (45.312, d4, None),
        (INF, 0.86, None),  # 5
        (-36.255, 1.0, 1.78831),
        (-561.52, 0.82, None),
        (INF, 3.23, None),
        (347.472, 3.35, 1.48749),
        (-16.332, 0.5, None),  # 10
        (INF, d11, None),
        (-85.73, 1.79, 1.7985),
        (-27.436, 0.94, None),
        (-17.016, 0.8, 1.805),
        (-259.281, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-17")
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
