"""Zoom lens, 13 elements, 4.82 to 102.54 mm, f/1.67 to 3.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.65, 24.85, 8.06, 10.07),
    2: (24.0, 1.5, 14.78, 3.36),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (1.7419007, -0.0052359383, 0.0014971721, 4.6523123e-05, -0.00010000266, 1.3677271e-05, 2.0091869e-06, -8.8109492e-07, 9.1289923e-08),
    14: (0.433056, -0.0054234803, 0.0017173315, -0.00037957956, 5.713389e-05, -5.9353837e-06, -1.5544458e-06, 3.392862e-07, -4.3765378e-09),
    16: (-0.1113991, 0.00022615668, -4.1248257e-05, 8.7632146e-07, 1.683101e-06, -2.5972466e-07, -7.5128394e-08, 2.8500357e-08, -2.4785133e-09),
    17: (0.0062459, 0.00033012895, 4.9825118e-05, 4.7147813e-06, -3.342545e-06, 7.922274e-07, -6.0378299e-09, -7.8511023e-09, -1.442507e-10),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (55.7258, 1.3, 1.84666),  # 1
        (31.468, 5.51, 1.497),
        (180.7851, 0.1, None),
        (38.3981, 3.85, 1.497),
        (214.4163, 0.1, None),  # 5
        (28.185, 3.65, 1.72916),
        (69.4144, d7, None),
        (58.5203, 0.6, 1.883),
        (5.7994, 2.99, None),
        (-80.4441, 0.61, 1.90366),  # 10
        (8.141, 3.05, 1.92286),
        (INF, 0.1, None),
        (31.6059, 1.1, 1.53389),
        (30.7974, d14, None),
        (INF, 1.4, None),  # 15
        (9.3502, 3.05, 1.80348),
        (30.7059, 0.79, None),
        (10.3796, 0.6, 1.94595),
        (7.0036, d19, None),
        (18.071, 2.52, 1.48749),  # 20
        (-18.071, 0.65, None),
        (-9.9016, 0.55, 1.92286),
        (-14.6719, 0.1, None),
        (INF, 1.89, 1.62041),
        (-15.0932, d25, None),  # 25
        (INF, 1.7, 1.5168),
        (INF, 1.95, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069155B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
