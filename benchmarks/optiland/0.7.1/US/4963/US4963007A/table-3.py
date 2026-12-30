"""Projection television lens fully corrected for color, 7 lenses, f = 140.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (19.81, 4.16),
    2: (17.44, 3.0),
    3: (22.71, 5.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.3258, -1.1621e-07, -4.9544e-11, 1.8681e-14, -6.7047e-18, 1.1303e-21, -6.9308e-26),
    2: (0.0, 3.806e-09, -6.2373e-12, -2.5648e-15, 2.7436e-18, -5.4489e-22, 6.9514e-26),
    3: (0.0, -3.2858e-08, -4.796e-12, -1.6998e-16, 2.1168e-19, 1.9367e-23, -7.8372e-27),
    4: (0.0, 3.2858e-08, 4.796e-12, 1.6998e-16, -2.1168e-19, -1.9367e-23, 7.8372e-27),
    9: (0.0, -1.8988e-07, 7.9851e-11, -2.8921e-14, 5.4158e-18, -5.061e-22, -7.2986e-28),
    10: (0.0, 1.1973e-07, 1.5072e-10, -2.3489e-14, 8.1292e-18, 2.3668e-21, -5.5905e-25),
    11: (0.0, 5.1476e-08, 1.3917e-11, -2.1354e-14, 9.6526e-19, 2.4004e-21, -8.5472e-25),
    12: (0.0, 3.0763e-07, -8.2701e-11, -7.9401e-15, 4.0372e-18, -5.5063e-23, -1.1513e-24),
    13: (0.0, 1.6025e-07, -3.3837e-10, 8.2317e-14, 3.3406e-17, -1.6682e-20, 2.3173e-25),
    14: (0.0, -4.7193e-07, -7.7318e-11, 2.9802e-14, -5.7967e-18, 2.5949e-22, -4.0005e-26),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (118.0413, 19.0, 1.49354),  # 1
        (279.5864, 20.102, None),
        (-270.8739, 9.0, 1.59495),
        (270.8739, 14.9593, None),
        (171.0173, 40.5796, 1.51872),  # 5
        (-171.0173, 0.2, None),
        (83.7713, 35.633, 1.51872),
        (-1328.341, 9.975, None),
        (2057.521, 8.0, 1.59495),
        (85.7104, d10, None),  # 10
        (257.6417, 19.0, 1.49354),
        (-178.9754, 25.2767, None),
        (-69.6645, 5.0, 1.49354),
        (466.9425, d14, None),
        (INF, 6.5, 1.537),  # 15
        (INF, 4.81, 1.42),
        (INF, 5.75, 1.572),
        (INF, 0.0024, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4963007A/table-3")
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
