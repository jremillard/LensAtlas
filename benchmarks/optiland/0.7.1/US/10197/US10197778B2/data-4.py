"""Zoom lens, 11 elements, 4.8 to 18.72 mm, f/1.86 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d8, d11, d21
    1: (9.97, 11.27, 2.41),
    2: (11.29, 2.56, 9.8),
    3: (2.13, 0.62, 20.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.28333e-05, 3.96145e-07, -8.52497e-09, -4.1664e-11),
    14: (0.0, 9.89357e-05, -5.06533e-08, -2.57349e-08, 1.87913e-10),
    18: (0.0, -0.000195853, -6.38323e-06, -3.89524e-07, -7.96355e-09),
    19: (0.0, 0.000411532, 5.70748e-06, -7.64341e-07, 7.54527e-09),
}  # fmt: skip


def rows(d8, d11, d21):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (38.472, 1.7, 1.6968),  # 1
        (18.387, 6.93, None),
        (45.363, 1.3, 1.6968),
        (17.536, 5.48, None),
        (165.663, 0.9, 1.59522),  # 5
        (20.071, 4.9, None),
        (21.605, 1.24, 1.95906),
        (31.757, d8, None),
        (-12.502, 1.0, 1.89286),
        (-10.739, 0.45, 1.6968),  # 10
        (-41.108, d11, None),
        (INF, 0.4, None),
        (9.378, 3.51, 1.58313),
        (-53.7, 0.71, None),
        (9.486, 3.75, 1.497),  # 15
        (-12.581, 0.45, 1.90366),
        (14.105, 1.35, None),
        (12.741, 3.62, 1.4971),
        (64.411, 4.69, None),
        (12.093, 3.26, 1.85478),  # 20
        (11.946, d21, None),
        (INF, 2.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10197778B2/data-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
print(json.dumps(out))
