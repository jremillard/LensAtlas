"""Headset eyepiece, 4 elements, 25.43 to 23.93 mm. Optiland 0.7.1.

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
    1: (4.953, 1.57),
    2: (0.1, 6.427),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (7.5346, -3.2939e-05, 2.3282e-07, -1.2413e-09, 3.2616e-12, -2.2586e-15, -7.0843e-18, 0.0),
    3: (-96.963, -6.1282e-05, 3.616e-07, -2.0622e-09, 1.0896e-11, -4.4438e-14, 1.1038e-16, -1.2542e-19),
    4: (0.0, 8.799e-06, 3.4683e-09, -9.5474e-12, 5.4415e-14, -5.7759e-17, 1.5366e-21, 0.0),
    10: (3.3643, -1.7357e-05, 2.3658e-07, -1.6878e-09, 7.222e-12, -1.7501e-14, 2.2087e-17, -1.1147e-20),
    11: (-0.50335, 6.5383e-07, 1.4623e-08, -1.083e-10, 4.3178e-13, -9.7064e-16, 1.1507e-18, -5.4752e-22),
    12: (3.3643, -1.7357e-05, 2.3658e-07, -1.6878e-09, 7.222e-12, -1.7501e-14, 2.2087e-17, -1.1147e-20),
    18: (3.3643, -1.7357e-05, 2.3658e-07, -1.6878e-09, 7.222e-12, -1.7501e-14, 2.2087e-17, -1.1147e-20),
    19: (-0.50335, 6.5383e-07, 1.4623e-08, -1.083e-10, 4.3178e-13, -9.7064e-16, 1.1507e-18, -5.4752e-22),
}  # fmt: skip


def rows(d3, d19):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 12.0, None),  # 1
        (72.876, 6.165, 1.547),
        (-69.987, d3, None),
        (-154.01, 2.0, 1.547),
        (INF, 0.0, None),  # 5
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 9.072, 1.547),
        (-52.94, 2.0, 1.657),  # 10
        (-89.538, -2.0, "mirror"),
        (-52.94, -9.072, 1.547),
        (INF, -0.1, 1.533),
        (INF, -0.1, 1.533),
        (INF, 0.1, "mirror"),  # 15
        (INF, 0.1, 1.533),
        (INF, 9.072, 1.547),
        (-52.94, 2.0, 1.657),
        (-89.538, d19, None),
        (INF, 0.1, 1.533),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449660B2/embodiment-6")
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
