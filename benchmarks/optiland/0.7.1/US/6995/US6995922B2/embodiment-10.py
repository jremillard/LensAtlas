"""Zoom lens, 9 elements, 4.3944 to 12.6549 mm, f/2.8183 to 4.4487. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (0.9996, 6.69639, 5.58963, 1.27582, 1.19832, 0.90011),
    2: (4.05794, 3.63775, 3.35096, 3.51436, 1.19979, 0.89837),
    3: (6.79599, 0.8999, 0.9994, 5.86556, 1.19892, 0.89981),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0016305, -2.3942e-05, 4.9451e-07),
    3: (0.0, -0.00076763, 6.4278e-06, -7.397e-08),
    5: (0.0, 0.0011638, -2.2384e-05, -1.8966e-07),
    6: (0.0, 0.00030143, 3.1934e-06, -2.3254e-06),
    10: (0.0, -0.0004675, 1.3749e-06, -9.4928e-07),
    11: (0.0, 6.5795e-05, -4.482e-06, -6.3863e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-6.628, 7.2, 1.84666),  # 1
        (INF, 0.15, None),
        (8.6973, 2.4, 1.8061),
        (-23.8351, d4, None),
        (-9.2324, 0.8, 1.7432),  # 5
        (6.3171, 0.6, None),
        (9.4464, 1.4, 1.84666),
        (116.6983, d8, None),
        (INF, d9, None),
        (8.1004, 6.0304, 1.6935),  # 10
        (-9.7486, 0.15, None),
        (11.9785, 2.8414, 1.51742),
        (-5.3173, 0.7, 1.84666),
        (6.3164, d14, None),
        (9.8113, 2.1, 1.51742),  # 15
        (167.1713, d16, None),
        (11.2264, 1.6, 1.58423),
        (INF, 0.7, None),
        (INF, 0.6, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-10")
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
