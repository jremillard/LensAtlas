"""Zoom lens, 7 elements, 4.2 to 12.19 mm, f/2.87 to 5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (0.816, 9.133, 3.848, 0.95183),
    2: (3.275, 2.196, 8.326, 0.97992),
    3: (0.716, 0.793, 12.288, 1.00612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00113741, 7.61474e-05, 2.51338e-06, -2.2174e-07),
    6: (0.0, -0.00195393, 3.17909e-05, 1.20133e-05, -8.0903e-07),
    9: (0.0, -0.00109968, 5.84662e-05, -1.68925e-05, 3.22528e-06),
    10: (0.0, 0.000972533, 0.000128067, -2.56947e-05, 5.07878e-06),
    14: (0.0, -0.00146002, 9.99789e-05, -8.49354e-06, 2.84345e-07),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (41.616, 0.55, 1.83481),  # 1
        (11.433, 1.36, None),
        (INF, 7.5, 1.90366),
        (INF, d4, None),
        (37.224, 0.761, 1.83441),  # 5
        (4.893, 1.155, None),
        (8.317, 1.371, 1.84666),
        (56.394, d8, None),
        (4.411, 1.903, 1.4971),
        (-10.38, 0.1, None),  # 10
        (4.644, 1.8, 1.83481),
        (-6.372, 0.52, 1.90366),
        (2.489, d13, None),
        (26.143, 1.73, 1.4971),
        (-7.115, 0.78, None),  # 15
        (INF, 0.8, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526119B2/table-14")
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
