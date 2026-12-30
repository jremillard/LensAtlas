"""Zoom lens, 8 elements, 28.799 to 77.599 mm, f/3.45 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d16
    1: (39.3926, 0.0, 40.9879),
    2: (13.3639, 6.0, 51.9548),
    3: (0.7884, 12.0, 68.0428),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.4, -6.0429e-06, 3.5851e-10, -3.4196e-11, 2.683e-14),
}  # fmt: skip


def rows(d7, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (208.057, 1.8, 1.79631),  # 1
        (34.0, 0.03, 1.49521),
        (28.314, 4.5, None),
        (72.273, 1.8, 1.79668),
        (23.479, 4.3, None),  # 5
        (31.356, 5.1, 1.79504),
        (161.301, d7, None),
        (29.445, 3.5, 1.5168),
        (-309.15, 0.1, None),
        (19.79, 4.0, 1.48749),  # 10
        (-432.278, 4.3, None),
        (-54.895, 6.85, 1.79504),
        (16.97, 1.3, None),
        (35.019, 3.0, 1.62588),
        (-38.331, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5563739A/embodiment-4")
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
