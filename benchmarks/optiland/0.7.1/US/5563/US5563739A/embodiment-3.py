"""Zoom lens, 7 elements, 28.8 to 77.6 mm, f/4.2 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d15
    1: (34.3389, 0.0, 49.4333),
    2: (11.8219, 10.0, 59.6988),
    3: (0.9423, 15.0, 81.0821),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.427, -1.2737e-06, -4.4756e-09, -6.8479e-12, -1.3969e-14),
}  # fmt: skip


def rows(d6, d14, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (62.15, 1.7, 1.80411),  # 1
        (25.427, 4.0, None),
        (69.09, 1.7, 1.86994),
        (21.532, 5.88, None),
        (29.439, 3.7, 1.80458),  # 5
        (79.654, d6, None),
        (102.179, 2.5, 1.51454),
        (-92.066, 0.1, None),
        (21.269, 4.0, 1.6516),
        (203.932, 5.7, None),  # 10
        (-42.892, 5.0, 1.80458),
        (21.795, 1.0, None),
        (45.486, 4.0, 1.62588),
        (-24.299, d14, None),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5563739A/embodiment-3")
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
