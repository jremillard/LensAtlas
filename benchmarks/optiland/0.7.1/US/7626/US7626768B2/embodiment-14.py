"""Zoom lens, 8 elements, 6.57 to 18.74 mm, f/1.96 to 3.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (9.87, 2.33, 0.8, 0.49119),
    2: (4.64, 3.27, 3.09, 0.478877),
    3: (1.4, 4.8, 6.52, 0.468701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0010157, -2.4113e-05, 3.68148e-07, -5.16203e-10, -2.5529e-12),
    2: (0.0, 0.00105848, -1.21429e-05, -2.28661e-07, 1.0121e-08, 2.10694e-10),
    9: (0.0, -0.00087138, -4.11912e-05, -2.00496e-06, -8.00461e-08, 0.0),
    10: (0.0, -0.000473025, -4.68723e-05, -1.46586e-06, -1.85909e-08, 0.0),
    15: (0.0, -0.00822096, 0.000104367, 9.03387e-06, -9.34746e-07, 5.9347e-08),
    16: (0.0, -0.00640932, 0.00030487, -9.58281e-06, 2.27246e-07, -1.47484e-09),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (38.088, 0.72, 1.80139),  # 1
        (10.76, 1.68, None),
        (38.575, 1.32, 1.9068),
        (-42.703, 0.8, None),
        (-13.194, 0.6, 1.694),  # 5
        (19.949, d6, None),
        (7.492, 1.97, 1.497),
        (-29.304, 0.1, None),
        (8.036, 1.42, 1.497),
        (148.276, 1.65, None),  # 10
        (19.507, 0.6, 1.94595),
        (8.199, 3.09, None),
        (6.795, 1.46, 1.5927),
        (40.999, d14, None),
        (-9.861, 1.2, 1.7433),  # 15
        (-99.988, d16, None),
        (INF, 0.64, 1.54892),
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626768B2/embodiment-14")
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
