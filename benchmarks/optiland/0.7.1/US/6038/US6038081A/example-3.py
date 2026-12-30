"""Video camera zoom lens, 11 elements, 4.59 to 52.92 mm, f/1.66 to 2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d19
    1: (0.55, 19.72, 7.89, 7.63, 2.007192),
    2: (11.86, 8.41, 3.28, 12.24, 2.009091),
    3: (18.55, 1.72, 5.68, 9.84, 1.961181),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (9.9609, 0.0, -1.30064e-05, 5.00198e-08, 7.7081e-11, -1.82634e-12, 7.25944e-16),
    3: (31.779, 0.0, -1.31921e-06, 6.63602e-08, 1.21266e-10, -2.9556e-12, 1.70625e-15),
    11: (0.97712, 0.0, -0.00047396, 4.2519e-05, -2.2661e-06, 5.9082e-08, -6.0903e-10),
    12: (-0.36278, 6.4379e-06, -0.00042064, 4.865e-05, -2.4674e-06, 6.16579e-08, -6.1496e-10),
    13: (1.9258, 0.0, -0.00036906, 3.3913e-05, -2.0793e-06, 5.4339e-08, -5.6412e-10),
    15: (-1.3958, 0.0, 9.1914e-05, 2.8443e-05, -2.1473e-06, 6.6675e-08, -8.0236e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (63.127, 5.2, 1.5247),  # 1
        (-29.046, 1.42, 1.583),
        (79.642, 0.19, None),
        (21.656, 3.31, 1.58913),
        (-65.096, d5, None),  # 5
        (29.255, 0.55, 1.7725),
        (4.712, 2.7, None),
        (-7.285, 0.55, 1.58144),
        (7.285, 2.3, 1.84666),
        (-130.838, d10, None),  # 10
        (15.517, 2.55, 1.497),
        (-36.276, d12, None),
        (17.295, 3.2, 1.497),
        (-14.0, 1.5, 1.583),
        (9.694, 0.35, None),  # 15
        (12.558, 4.1, 1.58913),
        (-12.558, d17, None),
        (INF, 4.48, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038081A/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
