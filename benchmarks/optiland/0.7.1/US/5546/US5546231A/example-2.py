"""Zoom lens, 10 elements, 4.63 to 44.11 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17, d19
    1: (1.0, 19.2, 5.97, 7.08, 1.00801),
    2: (11.06, 9.14, 2.88, 10.17, 1.019239),
    3: (16.9, 3.3, 4.92, 8.13, 1.016745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.0389, 5.6732e-05, 5.6748e-06, -7.2019e-07, 0.0),
    11: (0.0044193, -9.4066e-05, -9.8544e-06, 1.2782e-08, 6.6205e-09),
    12: (-2.6747, 5.0118e-05, 1.5318e-06, -1.0196e-07, 1.3842e-09),
    14: (-0.090173, -8.3787e-05, -2.1086e-06, 1.2849e-07, -1.7031e-09),
    17: (-0.19878, 0.00015208, 1.3108e-07, 2.7325e-08, -5.653e-10),
}  # fmt: skip


def rows(d6, d11, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (43.975, 1.2, 1.583),  # 1
        (16.758, 0.2, None),
        (16.927, 6.8, 1.48749),
        (-62.088, 0.2, None),
        (17.233, 3.1, 1.5254),  # 5
        (48.592, d6, None),
        (-62.078, 0.55, 1.72916),
        (5.1, 2.35, None),
        (-10.304, 1.2, 1.5254),
        (7.348, 2.4, 1.583),  # 10
        (-33.796, d11, None),
        (14.856, 2.9, 1.492),
        (-50.0, d13, None),
        (16.187, 4.5, 1.5254),
        (-10.192, 1.3, 1.5834),  # 15
        (11.14, 4.3, 1.5254),
        (-12.758, d17, None),
        (INF, 4.9, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5546231A/example-2")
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
