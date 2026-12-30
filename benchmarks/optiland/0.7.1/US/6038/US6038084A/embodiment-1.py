"""Zoom lens, 11 elements, 4.1 to 39 mm, f/1.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d8, d18, d24, d26
    1: (36.27, 1.584, 3.516, 1.008515),
    2: (9.668, 13.825, 2.553, 1.082946),
    3: (0.5, 40.37, 0.5, 1.761854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.1906e-05, 3.194e-07, 1.0803e-10, -1.4076e-11, 6.0568e-14),
    6: (0.0, -0.00019148, 8.4012e-07, -7.6785e-09, 0.0, 0.0),
    10: (0.0, -6.325e-05, -6.2077e-08, 6.8251e-10, -3.2807e-11, -1.053e-13),
    19: (0.0, -0.00067047, -3.1691e-05, 2.4135e-06, -4.4738e-08, 6.094e-10),
    24: (0.0, 0.00050458, -7.6708e-07, 3.7831e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d18, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (19.084, 1.0, 1.74957),  # 1
        (12.301, 0.01, None),
        (12.099, 0.632, 1.85),
        (9.647, 6.635, None),
        (-62.98, 0.6, 1.48749),  # 5
        (13.723, 0.332, None),
        (19.737, 2.0, 1.7885),
        (66.966, d8, None),
        (INF, 0.0, None),
        (16.018, 1.937, 1.71751),  # 10
        (-60.272, 0.1, None),
        (9.743, 2.482, 1.7545),
        (191.786, 0.1, None),
        (71.489, 1.383, 1.83741),
        (6.912, 1.711, None),  # 15
        (61.956, 0.692, 1.82329),
        (-598.634, 0.082, None),
        (INF, d18, None),
        (-8.823, 0.6, 1.59304),
        (16.377, 0.1, None),  # 20
        (13.86, 0.634, 1.7985),
        (15.197, 0.098, None),
        (15.491, 3.101, 1.7545),
        (-6.688, d24, None),
        (INF, 3.4, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038084A/embodiment-1")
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
