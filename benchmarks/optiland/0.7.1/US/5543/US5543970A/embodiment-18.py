"""Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.33 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d18
    1: (26.688, 1.5, 6.0, 6.0, 11.480268),
    2: (12.583, 15.605, 2.951, 9.049, 11.481885),
    3: (0.999, 27.189, 6.153, 5.847, 11.481373),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.3956e-05, -3.0386e-08, -7.3196e-10),
    15: (0.0, -0.00010319, 9.384e-08, 1.5434e-09),
}  # fmt: skip


def rows(d4, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (33.829, 1.4, 1.84666),  # 1
        (21.062, 1.5, None),
        (22.91, 4.9, 1.713),
        (-188.79, d4, None),
        (72.383, 1.0, 1.7725),  # 5
        (13.85, 2.5, None),
        (-16.936, 1.0, 1.713),
        (21.644, 2.3, 1.84666),
        (-137.829, d9, None),
        (INF, d10, None),  # 10
        (15.531, 4.5, 1.7725),
        (-304.032, 3.7, None),
        (-27.595, 1.5, 1.84666),
        (24.364, 1.8, None),
        (24.018, 4.5, 1.713),  # 15
        (-17.053, d16, None),
        (INF, 4.0, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-18")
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
