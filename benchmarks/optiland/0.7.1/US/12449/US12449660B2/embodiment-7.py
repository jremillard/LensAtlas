"""Headset eyepiece, 4 elements, 25.4 to 23.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d19
    1: (4.884, 1.37),
    2: (0.1, 6.154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -2.923e-05, 2.0283e-07, -6.6271e-10, -2.4062e-12, 2.7147e-14, -8.3399e-17, 7.7536e-20),
    3: (0.0, -2.5948e-05, 8.6459e-08, -7.3762e-12, -2.613e-14, -8.6235e-15, 4.6143e-17, -7.7351e-20),
    4: (0.0, 8.2913e-06, 4.1865e-10, 6.3604e-12, 0.0, 0.0, 0.0, 0.0),
    10: (52.222, 1.6258e-05, -1.3258e-07, 8.414e-10, -3.3251e-12, 7.6933e-15, -9.3893e-18, 4.6671e-21),
    11: (-13.984, -1.1942e-06, 7.3026e-09, -3.8825e-11, 1.1984e-13, -1.9609e-16, 1.5024e-19, -2.8697e-23),
    12: (52.222, 1.6258e-05, -1.3258e-07, 8.414e-10, -3.3251e-12, 7.6933e-15, -9.3893e-18, 4.6671e-21),
    18: (52.222, 1.6258e-05, -1.3258e-07, 8.414e-10, -3.3251e-12, 7.6933e-15, -9.3893e-18, 4.6671e-21),
    19: (-13.984, -1.1942e-06, 7.3026e-09, -3.8825e-11, 1.1984e-13, -1.9609e-16, 1.5024e-19, -2.8697e-23),
}  # fmt: skip


def rows(d3, d19):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 12.0, None),  # 1
        (72.48, 6.083, 1.545),
        (-73.832, d3, None),
        (-181.175, 2.0, 1.657),
        (INF, 0.0, None),  # 5
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 1.825, 1.657),
        (194.941, 9.533, 1.545),  # 10
        (-89.819, -9.533, "mirror"),
        (194.941, -1.825, 1.657),
        (INF, -0.1, 1.533),
        (INF, -0.1, 1.533),
        (INF, 0.1, "mirror"),  # 15
        (INF, 0.1, 1.533),
        (INF, 1.825, 1.657),
        (194.941, 9.533, 1.545),
        (-89.819, d19, None),
        (INF, 0.1, 1.533),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449660B2/embodiment-7")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
