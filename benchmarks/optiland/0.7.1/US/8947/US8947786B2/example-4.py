"""Zoom lens, 10 elements, 2.84 to 7.82 mm, f/1.46 to 2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.14  # no value depends on it

POSITIONS = {  # d10, d11, d19
    1: (11.85, 8.26, 5.0),
    2: (2.74, 4.79, 8.47),
    3: (1.63, 1.33, 11.94),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    9: (-4.87656, -0.000803212, 0.000149916, 2.60125e-05, 2.92345e-06, -1.18684e-06, 5.99945e-08, 2.21698e-08, -1.29634e-09, 1.16419e-09, 6.91799e-12, -2.67109e-11, -4.4857e-12, -5.6275e-13, 3.31303e-14, 3.4694e-14, 6.38557e-15, 2.6785e-16, -2.3587e-16),
    10: (-67.8381, -0.00071752, 2.47294e-05, 9.61191e-06, -3.82686e-07, -8.13841e-09, -1.30558e-10, 5.21048e-12, 1.16805e-14, 1.50561e-15, 9.84807e-17, 4.21223e-18, 1.29363e-19, 4.46466e-21, 1.88547e-22, 8.57691e-25, 3.45069e-25, 1.86092e-26, 6.63338e-28),
    12: (1.09986, 0.000184801, -0.000456479, 5.86107e-05, -3.8372e-06, -3.26237e-06, -1.02756e-06, 5.12768e-07, -5.8194e-08, -8.66467e-09, -7.26616e-10, 6.94879e-10, 2.63256e-11, -1.02624e-11, -3.74689e-12, -3.15781e-13, 6.99035e-14, 4.5848e-14, -6.05001e-15),
    13: (-359483.0, 0.000272193, 0.0007707, -0.000316217, 0.000108414, -1.05165e-05, -2.30534e-06, 7.23979e-08, 8.12579e-08, 9.32165e-09, -3.59107e-09, 1.36437e-10, -1.27259e-10, 7.96313e-12, 3.4797e-12, 3.26319e-13, -3.79536e-14, -2.23374e-14, 2.19562e-15),
}  # fmt: skip


def rows(d10, d11, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (22.7189, 4.0, 1.7725),  # 1
        (11.4766, 3.15, None),
        (17.941, 4.0, 1.83481),
        (7.0699, 2.91, None),
        (23.5228, 1.22, 1.83481),  # 5
        (7.876, 2.18, None),
        (27.8831, 2.28, 1.84666),
        (-19.4582, 0.24, None),
        (-22.9241, 1.43, 1.80001),
        (108.7352, d10, None),  # 10
        (INF, d11, None),
        (9.4956, 2.3, 1.56865),
        (433.312, 0.1, None),
        (19.2161, 0.8, 1.72916),
        (7.7958, 4.5, 1.497),  # 15
        (-9.2217, 0.1, None),
        (25.4943, 0.8, 1.801),
        (5.581, 3.61, 1.497),
        (-32.3197, d19, None),
        (INF, 1.5, 1.51633),  # 20
        (INF, 1.85, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8947786B2/example-4")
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
