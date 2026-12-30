"""Zoom lens, 11 elements, 7.85 to 62.8 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d7, d10, d15, d20
    1: (1.0, 6.5, 27.0, 17.04789, 13.419662),
    2: (9.92095, 14.0, 10.57905, 11.56013, 18.905794),
    3: (22.90002, 8.60227, 2.99771, 14.20316, 16.264485),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.3249e-05, 2.7525e-08, -1.2317e-09, 3.2298e-12),
    17: (0.0, 2.9747e-05, -7.2779e-08, -7.6127e-11, 5.3172e-12),
}  # fmt: skip


def rows(d5, d7, d10, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (72.4877, 1.5, 1.860741),  # 1
        (37.9615, 8.0, 1.603001),
        (-235.8323, 0.5, None),
        (30.5625, 5.7452, 1.6968),
        (88.5963, d5, None),  # 5
        (-87.2833, 1.2, 1.58913),
        (8.9513, d7, None),
        (-24.2898, 1.5, 1.723421),
        (10.0575, 3.4086, 1.860741),
        (70.4631, d10, None),  # 10
        (INF, 1.0, None),
        (18.3247, 3.1652, 1.5168),
        (-21.1803, 2.0, None),
        (-14.7684, 2.0, 1.723421),
        (-34.2152, d15, None),  # 15
        (21.2261, 5.9965, 1.5168),
        (-59.9723, 0.1042, None),
        (25.183, 4.9944, 1.5168),
        (-18.9683, 2.5, 1.860741),
        (-136.6006, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5898525A/example-1")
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
