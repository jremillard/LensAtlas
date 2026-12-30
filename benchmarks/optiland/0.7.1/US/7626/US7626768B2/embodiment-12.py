"""Zoom lens, 8 elements, 7.5 to 21.38 mm, f/1.96 to 3.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (14.0, 5.39, 0.65, 0.477754),
    2: (6.13, 6.38, 3.49, 0.487495),
    3: (1.15, 9.37, 6.5, 0.487855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000823589, -2.32953e-05, 4.76324e-07, -4.68996e-09, 2.0033e-11),
    2: (0.0, 0.000918013, -1.56289e-05, -3.09049e-07, 2.31994e-08, -2.15404e-10),
    12: (0.0, 0.00106746, 4.78234e-06, 5.17213e-07, -3.58877e-09, 0.0),
    15: (0.0, 0.000148298, 4.39621e-05, -4.3151e-06, 2.34094e-07, -4.28919e-09),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (27.549, 1.41, 1.9211),  # 1
        (8.142, 2.25, None),
        (10.099, 1.85, 1.94595),
        (26.525, 1.78, None),
        (-11.762, 0.6, 1.72916),  # 5
        (-166.667, d6, None),
        (8.538, 1.96, 1.56907),
        (INF, 0.1, None),
        (7.083, 2.15, 1.497),
        (33.148, 2.11, None),  # 10
        (-22.428, 0.6, 1.9211),
        (11.132, 1.49, None),
        (12.933, 1.8, 1.5927),
        (-11.41, d14, None),
        (-6.312, 0.8, 1.5247),  # 15
        (-9.596, d16, None),
        (INF, 0.64, 1.54892),
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626768B2/embodiment-12")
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
