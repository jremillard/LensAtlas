"""Zoom lens, 10 elements, 4.380 to 41.172 mm, f/3.259 to 5.938. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19
    1: (0.594, 13.705, 4.268, 3.178),
    2: (8.552, 5.685, 10.526, 3.0),
    3: (18.765, 1.05, 14.662, 2.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-50.0, -0.002060463, 0.0001216407, -2.701659e-06, 1.605631e-08),
    9: (-6.61109, -0.0009372677, 0.0001074454, -2.192468e-06, 0.0),
    13: (-0.92312, 0.0002542013, -1.709538e-05, 1.210068e-05, -2.86037e-07),
    14: (-9.33196, 0.0005287963, -1.292466e-05, 1.078911e-05, 0.0),
    18: (-2.26545, 4.565649e-05, 0.0, 0.0, 0.0),
    19: (-10.8915, -0.0003893052, -4.814758e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (23.422, 0.9, 1.931046),  # 1
        (17.154, 2.73, 1.497601),
        (56.05, 0.1, None),
        (26.563, 1.89, 1.821618),
        (91.0, d5, None),  # 5
        (94.751, 0.6, 1.873083),
        (6.046, 2.69, None),
        (-76.812, 0.61, 1.79876),
        (8.596, 0.27, None),
        (9.764, 1.66, 1.92286),  # 10
        (95.084, d11, None),
        (INF, 0.3, None),
        (4.644, 1.54, 1.579702),
        (-14.698, 0.1, None),
        (5.63, 1.14, 1.651626),  # 15
        (8.875, 0.45, 1.856598),
        (3.205, d17, None),
        (49.377, 1.71, 1.49706),
        (-11.633, d19, None),
        (INF, 0.3, 1.516798),  # 20
        (INF, 0.3, None),
        (INF, 0.5, 1.516798),
        (INF, 0.4, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369023B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
