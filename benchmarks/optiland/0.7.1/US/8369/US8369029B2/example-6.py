"""Miniature camera lens, 5 elements, 4.35 mm, f/2.80. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3
    1: (0.148,),
    2: (0.231,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.74752, 0.205487, -0.194297, 0.257694, -0.259323, 0.204928, -0.0987673),
    3: (-1.0, 0.0211486, 0.0614295, -0.2566, 0.347431, 0.043132, -0.254629),
    4: (0.0, 0.0372781, -0.0722502, 0.31531, -0.877767, 1.3156, -0.752179),
    5: (9.14711, 0.00191648, -0.0209256, 0.123755, -0.304789, 0.439831, -0.224312),
    6: (0.0, -0.150398, -0.175748, 0.374743, -0.435413, 0.213614, 0.0),
    7: (0.0, -0.10618, -0.141836, 0.136109, -0.0552458, 0.0132038, 0.0),
    8: (3.54783, 0.0338942, 0.0324926, -0.214631, 0.311662, -0.168432, 0.0333122),
    9: (-3.72428, -0.116133, 0.131549, -0.113866, 0.0673514, -0.0175138, 0.00144563),
    10: (2.99173, -0.0123605, -0.0294702, 0.0122142, -0.000780001, -0.000206224, 2.44628e-05),
    11: (-7.45858, -0.0558785, 0.0144546, -0.00584318, 0.00154507, -0.000207424, 1.11486e-05),
}  # fmt: skip


def rows(d3):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, -0.179, None),  # 1
        (1.699185, 0.564, 1.544),
        (-29.874824, d3, None),
        (-27.107617, 0.276, 1.65),
        (3.880729, 0.531, None),  # 5
        (-16.628363, 0.389, 1.544),
        (-23.752969, 0.221, None),
        (-2.867529, 0.701, 1.544),
        (-1.16882, 0.571, None),
        (-8.348821, 0.544, 1.544),  # 10
        (1.984392, 0.7, None),
        (INF, 0.3, 1.516),
        (INF, 0.309, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369029B2/example-6")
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
