"""Zoom lens, 6 elements, 39.33 to 101.34 mm, f/4.66 to 9.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (16.7794, 6.782024),
    2: (8.11182, 28.7004),
    3: (2.7119, 63.883161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.1667, -8.9113e-05, -4.2061e-07, 1.794e-09, -8.7827e-12),
    4: (0.0, -5.2036e-05, -5.5691e-08, 0.0, 0.0),
    9: (0.0, 4.8932e-05, -2.5441e-08, 7.0566e-09, -3.0351e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (136.5028, 1.5, 1.717),  # 1
        (61.1744, 2.3676, None),
        (28.8644, 2.0, 1.49241),
        (31.9817, 5.498, None),
        (58.7607, 2.7639, 1.78472),  # 5
        (23.9349, 7.863, 1.61405),
        (-20.4334, 1.0, None),
        (INF, d8, None),
        (-54.4405, 3.6, 1.54814),
        (-28.2114, 4.9106, None),  # 10
        (-11.1727, 1.6, 1.64),
        (-57.3074, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808812A/embodiment-2")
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
