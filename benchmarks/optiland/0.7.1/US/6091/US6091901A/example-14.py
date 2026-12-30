"""Zoom lens, 9 elements, 26.37 to 124.19 mm, f/4.6 to 13.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (1.75, 3.0, 13.18, 5.98055),
    2: (24.54, 14.61, 2.0, 57.49155),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (4.9725, -5.4287e-05, -2.4259e-07, 6.3938e-08, -5.3304e-10),
    16: (0.0, 6.1865e-05, -9.0031e-08, 1.2319e-08, 3.0825e-11),
    17: (0.0, -3.3412e-05, -4.0845e-07, 1.9364e-08, -1.2106e-10),
    18: (0.0, -0.00012451, 6.3974e-07, -1.4243e-09, -1.5577e-12),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (2090.727, 1.2, 1.74471),  # 1
        (20.793, 0.6, None),
        (21.642, 3.49, 1.69229),
        (-101.899, d4, None),
        (-56.374, 1.0, 1.85169),  # 5
        (22.627, 1.89, 1.847),
        (563.881, 0.92, None),
        (17.055, 1.99, 1.6687),
        (323.738, 0.53, None),
        (INF, d10, None),  # 10
        (-16.135, 1.0, 1.86337),
        (104.653, 0.32, None),
        (82.894, 2.61, 1.487),
        (-17.18, 0.2, None),
        (-168.227, 3.94, 1.52677),  # 15
        (-9.445, d16, None),
        (-12.925, 1.75, 1.6779),
        (60.418, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091901A/example-14")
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
print(json.dumps(out))
