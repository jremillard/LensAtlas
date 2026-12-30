"""Projection zoom lens, 16 elements, 1 to 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d16, d24, d30
    1: (0.618, 1.838, 0.129, 1.135, 0.024, -0.006426862),
    2: (0.287, 1.164, 0.905, 0.587, 0.802, -0.01585387),
    3: (0.206, 0.044, 1.306, 0.518, 1.67, -0.02975201),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (18.40949, -0.0216048, 0.262828, -0.148178, -0.0297724, 0.0643213, -0.00481675, -0.0177156, -0.00100295, 0.00988286, -0.00330187),
    2: (-9.99554, -0.0176603, 0.226236, -0.153432, -0.00279709, 0.0135884, 0.00664252, -0.000741642, -0.00132997, 0.00223125, -0.00161665),
    25: (0.0, 0.0, -0.0642221, -0.094762, 0.106517, 0.0579861, -0.0448647, -0.0500536, 0.0345129, 0.0, 0.0),
    26: (0.0, 0.0, -0.051612, -0.0714236, 0.0787214, 0.0549187, -0.0230056, -0.0617501, 0.0354761, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d16, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (-6.749, 0.258, 1.491),  # 1
        (-6.806, 0.082, None),
        (65.413, 0.094, 1.8081),
        (4.003, 0.089, 1.5891),
        (1.301, 0.601, None),  # 5
        (-2.381, 0.078, 1.497),
        (3.184, d7, None),
        (4.004, 0.376, 1.5955),
        (-3.447, 0.01, None),
        (4.973, 0.141, 1.8052),  # 10
        (16.741, d11, None),
        (2.445, 0.182, 1.6034),
        (-2.445, 0.054, 1.8052),
        (-5.262, d14, None),
        (-2.784, 0.049, 1.6968),  # 15
        (3.236, d16, None),
        (3.974, 0.056, 1.834),
        (1.46, 0.394, 1.497),
        (-1.46, 0.035, None),
        (-1.204, 0.066, 1.834),  # 20
        (5.914, 0.335, 1.497),
        (-1.56, 0.009, None),
        (6.004, 0.404, 1.497),
        (-1.72, d24, None),
        (-2.471, 0.164, 1.491),  # 25
        (-3.587, 0.014, None),
        (-7.109, 0.191, 1.8052),
        (-2.681, 1.96, None),
        (INF, 1.69, 1.5163),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223435B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
