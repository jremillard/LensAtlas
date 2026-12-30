"""Zoom lens, 7 elements, 6.34 to 18.07 mm, f/2.2 to 4.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (10.02, 6.58, 0.56, 0.50963),
    2: (4.53, 7.54, 3.05, 0.494184),
    3: (1.15, 9.54, 6.5, 0.520854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000483418, -3.76316e-05, 1.8065e-06, -3.87164e-08, 3.27232e-10),
    2: (0.0, 9.08249e-05, -4.08304e-05, -1.54844e-07, 9.31813e-08, -3.03998e-09),
    7: (0.0, -0.000588057, 2.34603e-07, -2.12783e-07, 1.84163e-08, 0.0),
    8: (0.0, 0.000726207, -5.68176e-06, 2.14998e-07, 1.28436e-08, 0.0),
    13: (0.0, -0.00443529, -0.000256504, 3.59018e-05, -2.61866e-06, 2.56084e-08),
    14: (0.0, -0.00441608, 1.47767e-05, 3.81834e-06, -2.85526e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (14.634, 0.72, 1.8208),  # 1
        (5.433, 2.8, None),
        (9.861, 1.73, 1.75211),
        (93.805, 1.01, None),
        (-10.69, 0.6, 1.72916),  # 5
        (111.312, d6, None),
        (6.352, 1.92, 1.694),
        (-15.491, 0.1, None),
        (11.532, 0.75, 1.94595),
        (6.104, 1.94, None),  # 10
        (-10.969, 1.05, 1.51823),
        (-6.223, d12, None),
        (-15.663, 1.2, 1.5247),
        (-368.432, d14, None),
        (INF, 0.64, 1.54892),  # 15
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626768B2/embodiment-24")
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
