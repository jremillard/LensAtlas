"""Zoom lens, 9 elements, 82 to 234 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (5.535, 9.08, 29.027038),
    2: (23.685, 4.579, 48.790982),
    3: (28.473, 1.0, 95.258294),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -6.1722e-05, -1.6007e-07, 8.0476e-10, -5.6202e-12, 4.7071e-15),
    14: (0.0, -3.2203e-05, 6.3012e-07, -1.5013e-08, 1.8658e-10, -9.024e-13),
    17: (0.0, -4.8594e-05, 5.7978e-07, -1.436e-08, 1.7839e-10, -8.5458e-13),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (36.993, 5.48, 1.805),  # 1
        (100.363, 6.4, None),
        (24.493, 7.0, 1.48749),
        (192.356, 0.1, None),
        (177.167, 1.3, 1.70055),  # 5
        (20.018, d6, None),
        (-31.209, 0.9, 1.85),
        (101.241, 3.03, None),
        (-328.159, 4.06, 1.48749),
        (-15.566, 1.95, None),  # 10
        (44.887, 3.76, 1.48749),
        (-22.013, 0.1, None),
        (INF, d13, None),
        (-34.985, 0.75, 1.85),
        (27.438, 2.0, None),  # 15
        (-40.087, 0.75, 1.805),
        (103.884, 0.1, None),
        (95.499, 2.57, 1.7985),
        (-26.962, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-15")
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
