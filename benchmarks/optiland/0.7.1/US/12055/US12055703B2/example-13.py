"""Eyepiece for an electronic viewfinder, 5 elements, 17.45 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.87  # no value depends on it

POSITIONS = {  # d3, d11
    1: (2.022, 1.905),
    2: (2.334, 1.595),
    3: (2.93, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.08884, 8.42e-05, -8.15e-07, 5.98e-09, -2.31e-11),
    6: (-0.903298, 0.000176342, -6.18e-07, -1.99e-11, 1.23e-11),
    9: (-1.06676, 9.97e-05, -1.37e-07, -1.31e-09, 9.42e-12),
    11: (0.0, -0.000125046, 7.77e-07, -2.66e-09, 0.0),
    12: (0.0, -4.76149e-06, 3.10404e-07, -8.18407e-10, 0.0),
    13: (0.0, 0.0, 1.81911e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 1.2, 1.521),  # 1
        (INF, 4.0, None),
        (INF, d3, None),
        (38.776, 6.3687, 1.816),
        (-12.5871, 3.5857, None),  # 5
        (-6.6567, 1.9, 1.8081),
        (-32.3748, 0.3, None),
        (-57.5405, 4.834, 1.816),
        (-10.639, 0.3, None),
        (-25.5308, 2.9964, 1.51633),  # 10
        (-23.8389, d11, None),
        (96.2992, 1.5, 1.49171),
        (648.2457, 23.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-13")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
