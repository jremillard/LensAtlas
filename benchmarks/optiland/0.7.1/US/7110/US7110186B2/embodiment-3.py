"""Zoom lens, 10 elements, 4.4 to 12.45 mm, f/3.56 to 4.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d24
    1: (0.75, 4.966, 8.246, 1.0, 0.99),
    2: (3.536, 2.18, 5.123, 4.123, 0.99),
    3: (5.216, 0.5, 1.5, 7.746, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000160836, 8.58892e-06, -3.03811e-07, 6.19147e-09),
    6: (0.0, -6.1902e-05, 9.92205e-06, -3.7607e-07, 7.36266e-09),
    12: (0.0, -0.000252116, -9.83812e-06, 3.15849e-06, -4.53587e-07),
    15: (0.0, -0.00010466, 9.48091e-06, -4.98136e-07, 3.14417e-08),
}  # fmt: skip


def rows(d6, d11, d14, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (18.626, 0.9, 1.93323),  # 1
        (7.97, 3.913, None),
        (INF, 12.0, 1.83962),
        (INF, 0.2, None),
        (18.475, 2.467, 1.77173),  # 5
        (-16.163, d6, None),
        (17.109, 0.5, 1.88815),
        (5.654, 1.275, None),
        (-8.111, 0.45, 1.70559),
        (5.626, 1.041, 1.93323),  # 10
        (17.256, d11, None),
        (12.978, 1.288, 1.81081),
        (-34.489, 1.0, None),
        (INF, d14, None),
        (14.072, 3.077, 1.58547),  # 15
        (-4.843, 0.6, 1.85505),
        (-8.763, d17, None),
        (15.203, 0.5, 1.83932),
        (4.98, 2.538, 1.48914),
        (-100.0, 5.492, None),  # 20
        (INF, 1.0, 1.51872),
        (INF, 1.12, None),
        (INF, 0.5, 1.51872),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110186B2/embodiment-3")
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
