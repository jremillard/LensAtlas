"""Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.74 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (10.406, 1.0, 2.837828),
    2: (5.264, 3.519, 2.836189),
    3: (1.5, 7.154, 2.808054),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00038905, 2.4379e-06, 3.8282e-07),
    12: (0.0, -0.0013386, -1.1975e-05, -5.3773e-06),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (13.38, 0.65, 1.7545),  # 1
        (5.89, 1.499, None),
        (12.328, 1.4, 1.5251),
        (5.632, 1.632, None),
        (7.068, 1.753, 1.84777),  # 5
        (10.246, d6, None),
        (INF, 1.5, None),
        (5.643, 1.901, 1.79073),
        (-74.805, 0.921, None),
        (-12.842, 0.6, 1.72145),  # 10
        (5.928, 0.4, None),
        (11.144, 2.17, 1.5251),
        (-9.099, d13, None),
        (11.107, 3.164, 1.5168),
        (56.703, 0.796, None),  # 15
        (INF, 3.4, 1.54426),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-6")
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
