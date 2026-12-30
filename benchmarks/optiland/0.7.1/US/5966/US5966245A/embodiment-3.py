"""Zoom lens, 13 elements, 7.52 to 60 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 14
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d13, d18, d23, d27
    1: (1.5, 39.842, 3.039, 0.1, 4.500224),
    2: (22.83, 18.512, 1.601, 1.535, 4.505609),
    3: (39.341, 2.0, 1.713, 1.423, 4.506988),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -4.541e-05, 1.0984e-08, -1.5415e-09),
    16: (-1.0, -1.7051e-05, -3.3448e-11, -2.1172e-09),
    24: (0.0, -4.4752e-08, -1.427e-08, -3.9118e-09),
}  # fmt: skip


def rows(d5, d13, d18, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (137.6711, 1.8, 1.84281),  # 1
        (66.4571, 5.6, 1.57098),
        (-271.6983, 0.1, None),
        (48.4907, 4.0, 1.75844),
        (131.0602, d5, None),  # 5
        (126.7542, 1.0, 1.62032),
        (15.7517, 6.9076, None),
        (-49.1898, 1.0, 1.57098),
        (49.7962, 0.2, None),
        (25.1187, 2.0, 1.85504),  # 10
        (92.7708, 2.9512, None),
        (-31.6994, 2.0, 1.62032),
        (85.3332, d13, None),
        (INF, 1.1, None),
        (22.2995, 4.1553, 1.57098),  # 15
        (-20.1628, 1.0629, None),
        (-15.8936, 1.0, 1.82017),
        (-79.7583, d18, None),
        (62.6218, 3.7459, 1.82017),
        (-31.3011, 0.1, None),  # 20
        (18.4299, 1.0, 1.81264),
        (10.3448, 4.9146, 1.62032),
        (-169.8183, d23, None),
        (9.5808, 1.4502, 1.69417),
        (6.0393, 5.3543, None),  # 25
        (INF, 5.0, 1.51825),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5966245A/embodiment-3")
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
