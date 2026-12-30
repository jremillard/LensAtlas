"""Zoom lens, 14 elements, 18.54 to 34.09 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d11, d17, d25
    1: (16.97, 0.89, 9.65, 38.454417),
    2: (4.86, 6.73, 3.82, 47.874611),
    3: (1.05, 9.64, 0.91, 54.290387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.332965e-06, 1.547466e-09, -4.27366e-12, 1.013502e-14),
    25: (0.0, 9.911284e-06, 1.760862e-08, -1.216068e-11, 2.611625e-13),
}  # fmt: skip


def rows(d6, d11, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (56.477, 2.2, 1.7725),  # 1
        (19.318, 16.34, None),
        (-56.001, 1.6, 1.804),
        (114.64, 3.12, None),
        (138.086, 2.4, 1.84666),  # 5
        (-182.979, d6, None),
        (126.45, 1.2, 1.84666),
        (27.627, 4.49, 1.48749),
        (-83.229, 0.15, None),
        (34.45, 4.45, 1.6398),  # 10
        (-78.015, d11, None),
        (INF, 2.91, None),
        (-51.628, 2.04, 1.883),
        (-2050.673, 1.49, None),
        (-46.631, 1.42, 1.72916),  # 15
        (39.508, 3.58, 1.84666),
        (-113.167, d17, None),
        (29.737, 6.88, 1.6968),
        (-41.111, 1.0, 1.7185),
        (-162.08, 0.15, None),  # 20
        (29.823, 1.31, 1.80518),
        (21.504, 3.27, None),
        (80.12, 9.21, 1.618),
        (-19.327, 1.6, 1.80518),
        (-60.421, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5710669A/example-2")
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
