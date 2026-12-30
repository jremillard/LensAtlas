"""Zoom lens, 11 elements, 6.39674 to 62.7004 mm, f/2.8042 to 3.5811. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d20
    1: (1.0, 23.39609, 5.09037, 3.9765, 4.89013),
    2: (13.05245, 11.34368, 0.98019, 5.27791, 7.69891),
    3: (22.1961, 2.2, 0.8, 10.9159, 2.24107),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9794, 3.516e-05, 1.8145e-07, -3.9751e-09, 0.0),
    19: (0.4551, -0.0001881, -8.4565e-06, 7.7469e-07, -1.7709e-08),
    20: (29.7489, -8.9536e-05, -1.01e-05, 9.8405e-07, -1.8918e-08),
}  # fmt: skip


def rows(d6, d11, d12, d18, d20):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (47.0685, 1.8, 1.84666),  # 1
        (30.5349, 0.16, None),
        (31.4093, 6.15, 1.497),
        (-375.8331, 0.15, None),
        (25.702, 4.25, 1.618),  # 5
        (96.3347, d6, None),
        (107.1331, 1.1, 1.883),
        (8.5079, 4.2, None),
        (-22.4321, 0.85, 1.51823),
        (10.735, 3.55, 1.84666),  # 10
        (60.3091, d11, None),
        (INF, d12, None),
        (7.8716, 3.5, 1.618),
        (-9.9498, 0.8, 1.6968),
        (-31.386, 0.2, None),  # 15
        (12.1116, 2.2, 1.48749),
        (30.8177, 0.8, 1.71736),
        (5.0799, d18, None),
        (10.0882, 2.9, 1.497),
        (-35.7059, d20, None),  # 20
        (INF, 1.2, 1.51633),
        (INF, 1.1, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829101B2/example-9")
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
