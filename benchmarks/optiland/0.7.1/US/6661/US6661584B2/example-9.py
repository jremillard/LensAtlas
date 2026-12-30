"""Zoom lens, 11 elements, 38 to 150.7 mm, f/4.95 to 12.05. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d16, d22
    1: (0.55, 5.25, 10.73, 8.646956),
    2: (3.72, 5.02, 7.19, 20.9253),
    3: (16.6, 5.76, 0.81, 66.505595),
}

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, -4.39802e-05, -6.34838e-07),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-22.775, 0.9, 1.84666),  # 1
        (-30.846, 0.12, None),
        (38.085, 2.2, 1.48749),
        (-38.085, d4, None),
        (-29.394, 0.7, 1.772499),  # 5
        (318.288, 1.28, None),
        (1348.363, 1.4, 1.84666),
        (-40.778, 0.7, None),
        (INF, d9, None),
        (-12.406, 0.9, 1.66532),  # 10
        (-30.045, 1.28, None),
        (-37.355, 2.0, 1.48749),
        (-11.679, 0.52, None),
        (23.084, 0.8, 1.84666),
        (14.711, 4.15, 1.48749),  # 15
        (-24.425, d16, None),
        (-34.323, 2.7, 1.84666),
        (-16.909, 0.98, None),
        (-17.115, 1.2, 1.772499),
        (170.924, 3.74, None),  # 20
        (-16.784, 1.3, 1.772499),
        (-59.506, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-9")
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
