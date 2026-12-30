"""Zoom lens, 7 elements, 4.51498 to 12.88808 mm, f/2.5879 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (12.82458, 1.66703, 0.84088, 1.2088),
    2: (5.03634, 7.338, 0.59964, 1.2088),
    3: (2.0, 12.75814, 0.58685, 1.2088),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00022492, 1.2214e-06, 9.4346e-10),
    8: (0.0, -0.00065411, -2.8593e-05, -2.233e-06),
    12: (0.0, 0.00094936, 1.5574e-05, 7.8767e-10),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (300.0, 1.5565, 1.6935),  # 1
        (INF, 0.2, None),
        (82.5564, 0.8, 1.7432),
        (5.1873, 1.4942, None),
        (6.3281, 2.268, 1.84666),  # 5
        (9.2079, d6, None),
        (INF, 1.0, None),
        (4.0105, 2.5184, 1.8061),
        (-11.4735, 0.5, 1.76182),
        (3.0569, 0.9411, None),  # 10
        (5.5852, 1.5226, 1.6935),
        (21.9403, d12, None),
        (24.5302, 1.8257, 1.7859),
        (-17.1746, d14, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6538824B1/example-6")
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
