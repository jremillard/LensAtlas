"""Zoom lens, 10 elements, 28.8 to 49 mm, f/4.1 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (10.2529, 4.827928),
    2: (6.7286, 11.591584),
    3: (2.0511, 26.865071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 1.768e-06, 2.898e-08, -3.755e-10, 7.895e-13),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (26.361, 3.3, 1.7481),  # 1
        (42.652, 2.6, None),
        (-31.414, 2.0, 1.84042),
        (11.592, 8.6, 1.57501),
        (-39.382, 0.6, None),  # 5
        (25.636, 2.4, 1.7481),
        (INF, 0.5, None),
        (INF, 3.6, 1.5186),
        (-12.813, 1.7, 1.86074),
        (-18.442, 2.51, None),  # 10
        (INF, 1.2, 1.7481),
        (-106.23, d12, None),
        (-22.651, 3.3, 1.84042),
        (-15.995, 2.5, None),
        (-14.584, 1.4, 1.80384),  # 15
        (-18.925, 2.8, None),
        (-12.278, 1.3, 1.62041),
        (-141.764, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-1")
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
