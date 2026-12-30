"""Zoom lens, 14 elements, 9.17 to 86.94 mm, f/2.9 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d23, d25, d29
    1: (1.8, 30.2796, 6.075, 4.5813, 3.9359, 0.999961),
    2: (8.5666, 24.8673, 4.376, 10.6699, 2.0, 1.000012),
    3: (22.6824, 10.3997, 1.9073, 15.937, 6.5627, 1.000095),
    4: (28.3033, 3.2, 1.89, 30.8487, 4.3992, 0.999836),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.1, -1.7675e-05, -1.3043e-07, -2.0242e-09, 1.0615e-11),
    19: (0.0, -3.1677e-05, 5.2912e-08, -4.5995e-10, 6.0246e-12),
}  # fmt: skip


def rows(d5, d11, d18, d23, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (71.2698, 1.2, 1.85026),  # 1
        (35.1339, 6.9, 1.49782),
        (-1401.48, 0.1, None),
        (32.8607, 5.2, 1.62041),
        (161.2228, d5, None),  # 5
        (93.925, 1.95, 1.7433),
        (8.994, 6.2, None),
        (-18.1325, 0.9, 1.58913),
        (27.1703, 0.7, None),
        (23.7608, 2.75, 1.84666),  # 10
        (-162.3377, d11, None),
        (31.1726, 0.9, 1.85026),
        (17.8107, 2.75, 1.49782),
        (-32.0272, 1.2, None),
        (INF, 1.2, None),  # 15
        (12.5579, 4.1, 1.60562),
        (-15.9905, 2.2, 1.762),
        (15.8803, d18, None),
        (23.6848, 3.0, 1.79668),
        (-21.5414, 0.7, None),  # 20
        (49.7067, 3.1, 1.49782),
        (-11.1874, 2.1, 1.834),
        (17.7867, d23, None),
        (21.1435, 3.0, 1.48749),
        (-288.8441, d25, None),  # 25
        (INF, 2.76, 1.5168),
        (INF, 1.441, None),
        (INF, 0.5, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7199940B2/example-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
