"""Zoom lens, 8 elements, 21.5 to 34.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (22.6, 38.06),
    2: (0.6, 51.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.14e-05, 1.23e-08, -5.72e-11, 5.823e-13),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (67.667, 2.4, 1.78797),  # 1
        (19.923, 3.0, None),
        (32.887, 2.0, 1.49108),
        (19.102, 14.95, None),
        (30.337, 5.0, 1.72825),  # 5
        (41.162, d6, None),
        (66.543, 3.5, 1.6727),
        (-152.688, 1.0, None),
        (INF, 2.0, None),
        (19.809, 10.0, 1.48749),  # 10
        (-125.581, 3.16, None),
        (-22.325, 1.5, 1.79504),
        (31.687, 2.0, None),
        (-48.87, 3.5, 1.50137),
        (-15.939, 0.4, None),  # 15
        (67.545, 5.0, 1.5186),
        (-37.8, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4540249A/embodiment-3")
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
print(json.dumps(out))
