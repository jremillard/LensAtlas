"""Zoom lens, 8 elements, 5.76 to 38.02 mm, f/3.56 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14, d18
    1: (0.9, 13.51, 5.51, 2.07, 0.433369),
    2: (7.07, 4.91, 7.57, 4.59, 0.431884),
    3: (15.1, 0.8, 13.59, 2.0, 0.368655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (15.0762, 1.99891e-05, 1.8871e-05, -4.93356e-07, 5.79296e-09),
    5: (-1.71473, 0.00143908, -8.73554e-06, 3.25128e-06, -9.9037e-08),
    8: (-0.972646, 0.000285067, -5.09863e-05, 0.0, 0.0),
    9: (0.0, 0.000375261, -5.47427e-05, 0.0, 0.0),
    13: (0.0, -0.000941271, 9.58343e-05, -7.29861e-06, 1.39391e-07),
    14: (0.0, -0.00159807, 0.000140543, -1.0186e-05, 2.05191e-07),
}  # fmt: skip


def rows(d3, d7, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (25.107, 0.6, 2.00178),  # 1
        (13.559, 2.55, 1.91082),
        (288.604, d3, None),
        (-26.112, 0.72, 1.8047),
        (4.823, 0.98, None),  # 5
        (6.421, 1.35, 1.94595),
        (10.716, d7, None),
        (4.587, 1.33, 1.58913),
        (-17.078, 0.1, None),
        (4.857, 1.18, 1.6935),  # 10
        (-49.94, 0.4, 1.8061),
        (2.906, d12, None),
        (11.831, 1.8, 1.5147),
        (-90.066, d14, None),
        (INF, 0.3, 1.5168),  # 15
        (INF, 0.3, None),
        (INF, 0.5, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8358471B2/lens-table-3")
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
