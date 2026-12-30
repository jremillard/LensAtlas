"""Zoom lens, 8 elements, 27.8 to 106.8 mm, f/4.6 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (2.5368, 12.6892, 6.127612),
    2: (8.951, 5.5244, 25.795618),
    3: (13.0853, 1.001, 62.935793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.0732, 8.8528e-05, 6.4277e-07, -1.7012e-08, 1.6039e-10),
    13: (3.2591, 0.00010705, 4.8272e-07, -1.8945e-10, 6.0176e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-37.2683, 1.5051, 1.84666),  # 1
        (-82.5096, 0.2059, None),
        (22.439, 2.8063, 1.51823),
        (-53.7689, d4, None),
        (-14.1245, 1.2479, 1.816),  # 5
        (17.3979, 0.2316, None),
        (16.2602, 2.0254, 1.7552),
        (-46.8538, 0.7319, None),
        (INF, 1.8336, None),
        (19.6204, 1.4879, 1.80518),  # 10
        (9.9819, 4.0126, 1.63246),
        (-15.9375, d12, None),
        (-20.5049, 2.6406, 1.71736),
        (-15.2839, 1.7478, None),
        (-11.3428, 1.2559, 1.63246),  # 15
        (69.7644, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025960A/lens-table-3")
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
