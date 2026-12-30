"""Zoom lens, 12 elements, 29.1 to 131.496 mm, f/4.515 to 12.536. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d17, d22
    1: (2.0, 3.2736, 9.3264, 7.800375),
    2: (11.1634, 1.5214, 4.8147, 28.473617),
    3: (14.8109, 0.77, 2.2023, 73.626801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.413e-06, -2.4734e-07, 4.6976e-09, -2.8838e-11),
    6: (0.0, 3.032e-06, -1.5313e-07, 2.8908e-09, -1.7181e-11),
    14: (0.0, -1.5581e-05, 1.4199e-06, -3.2394e-07, 6.2247e-09),
    17: (0.0, 0.0002141, -1.1316e-06, 1.7412e-07, -2.351e-09),
    18: (0.0, 0.00037883, -1.0046e-06, 8.4849e-09, -7.538e-11),
    21: (0.0, -0.00014558, -3.1844e-07, 1.248e-10, 3.2167e-11),
}  # fmt: skip


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-30.7103, 1.55, 1.497),  # 1
        (-23.5661, 0.1, None),
        (-26.2225, 0.65, 1.82999),
        (53.0653, 1.55, 1.80518),
        (-69.6393, 0.1, None),  # 5
        (18.3768, 1.8275, 1.788),
        (72.8696, d7, None),
        (-19.196, 1.0, 1.801),
        (11.092, 0.1768, None),
        (11.1315, 1.8863, 1.7847),  # 10
        (-33.8884, 0.9949, None),
        (INF, d12, None),
        (14.0262, 2.6939, 1.48749),
        (-11.4252, 0.1, None),
        (-9.8457, 1.0, 1.80518),  # 15
        (-50.3429, 2.1182, 1.58267),
        (-9.635, d17, None),
        (-9.0516, 1.0, 1.6968),
        (-16.0034, 3.2074, 1.84666),
        (-10.5537, 0.2151, None),  # 20
        (-12.2393, 1.2, 1.741),
        (110.4828, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342972B1/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
