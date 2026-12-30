"""Zoom lens for an instant camera, 87-224 mm, F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (60.188, 2.738, 152.442),
    2: (32.791, 5.967, 152.241),
    3: (9.477, 11.998, 151.822),
    4: (0.172, 16.723, 151.545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -8.7926e-07, 2.4773e-09, -8.3346e-12, -4.9026e-15, 4.8379e-17, -4.0489e-20),
    7: (0.0, -6.4937e-06, 3.1109e-09, -7.4365e-11, 8.8832e-14, 1.5862e-15, -5.3996e-18),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (78.1313, 2.07373, 1.69401),  # 1
        (30.0012, 7.26503, None),
        (-111.9979, 1.03687, 1.49354),
        (143.973, 0.0, None),
        (111.3747, 4.0, 1.81265),  # 5
        (275.4295, d6, None),
        (43.2028, 3.1106, 1.49354),
        (-2163.1731, 0.0, None),
        (31.1591, 9.33179, 1.48914),
        (-26.5027, 1.03687, 1.85504),  # 10
        (-37.4162, d11, None),
        (-147.427, 1.24499, 1.48914),
        (19.8176, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5485313A/table-8")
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
