"""Zoom lens for a digital camera, 10 elements, 4.45 to 12.7 mm, f/2.89 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d15, d17, d21
    1: (12.38, 1.1, 1.105, 1.1998),
    2: (4.928, 1.15, 5.106, 1.1999),
    3: (0.8, 1.695, 10.03, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0011002, -4.9358e-05, 1.2351e-06),
    4: (0.0, 0.00059048, -5.4586e-05, 9.6499e-07),
    14: (0.0, 0.00080102, 0.00015056, -6.979e-06),
    15: (0.0, 0.0032385, 0.00022838, 3.5975e-06),
    17: (0.0, -0.000208, 2.0642e-06, 1.6655e-07),
}  # fmt: skip


def rows(d6, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (10.526, 1.2, 1.85),  # 1
        (5.077, 3.231, None),
        (-21.07, 0.8, 1.522),
        (10.927, 1.982, None),
        (15.886, 1.5, 1.84666),  # 5
        (174.288, d6, None),
        (INF, 0.6, None),
        (9.287, 2.306, 1.7545),
        (-349.383, 0.1, None),
        (6.64, 2.719, 1.651),  # 10
        (-23.819, 0.01, 1.514),
        (-23.819, 0.7, 1.84666),
        (7.513, 1.067, None),
        (77.556, 1.5, 1.5834),
        (-28.791, d15, None),  # 15
        (-13.077, 1.0, 1.84666),
        (-59.445, d17, None),
        (14.286, 1.8, 1.7433),
        (-39.143, 0.7, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452729B2/example-6")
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
