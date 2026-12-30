"""Zoom lens, 6 elements, 5.01 to 15 mm, f/2.8 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d7, d8, d12, d14, d16
    1: (0.61, 11.061, 4.658, 1.076, 3.73, 1.001681),
    2: (7.58, 3.944, 2.48, 2.361, 4.72, 1.004268),
    3: (10.811, 0.8, 0.8, 3.319, 5.45, 0.996624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 6.4757e-08, -6.9089e-10, -9.889e-12, -1.5273e-13),
    2: (-1.0, 6.0032e-08, -6.474e-10, -1.0896e-11, -1.4525e-13),
    7: (0.0, -0.00037387, -6.4515e-06, -3.1567e-07, -1.0844e-08),
    9: (0.0, -0.00072871, -1.8543e-05, -3.4509e-07, -8.6695e-09),
    13: (0.0, -0.00025262, -1.2152e-05, 2.0869e-06, -8.9308e-08),
}  # fmt: skip


def rows(d3, d7, d8, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (20.681757, 0.0, 1001.0),  # 1
        (20.681952, 2.9, 1.694),
        (161.088, d3, None),
        (73.4, 0.75, 1.7725),
        (4.35, 2.86, None),  # 5
        (-19.55, 3.1, 1.7225),
        (-11.213, d7, None),
        (INF, d8, None),
        (5.271, 2.94, 1.58913),
        (-22.356, 0.25, None),  # 10
        (9.604, 0.7, 1.84666),
        (4.188, d12, None),
        (7.579, 3.96, 1.56384),
        (47.732, d14, None),
        (INF, 2.88, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069743A/example-10")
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
