"""Zoom lens, 10 elements, 5.8 to 29 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.29  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17, d21
    1: (0.8, 20.51, 4.71, 2.29, 0.795201),
    2: (13.07, 8.22, 14.46, 1.01, 0.7886),
    3: (18.76, 2.57, 17.97, 2.91, 0.786981),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.6906e-05, -3.4685e-07, 8.8712e-10),
    10: (0.0, -0.00014712, -1.9276e-07, -2.322e-08),
    12: (0.0, 0.00013723, 7.9423e-07, -3.083e-08),
    16: (0.0, -0.00014931, -1.0607e-06, 1.7224e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (26.184, 0.9, 1.84666),  # 1
        (20.063, 3.18, 1.72916),
        (88.619, d3, None),
        (509.856, 0.8, 1.83481),
        (7.883, 4.59, None),  # 5
        (-13.267, 0.7, 1.72916),
        (-71.438, 0.1, None),
        (33.633, 2.72, 1.84666),
        (-37.422, d9, None),
        (9.35, 3.0, 1.58913),  # 10
        (-8.201, 1.21, 1.56138),
        (-26.353, 0.1, None),
        (8.837, 2.59, 1.6968),
        (14.995, 1.5, 1.84666),
        (4.863, d15, None),  # 15
        (32.887, 3.0, 1.62041),
        (-12.536, d17, None),
        (INF, 1.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522349B2/table-2")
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
