"""Zoom lens, 5 elements, 2.9 to 6.5 mm, f/2.9 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d4, d6, d11
    1: (10.272, 1.05, 1.275, 0.463),
    2: (6.1915, 4.2464, 2.1591, 0.463),
    3: (4.5862, 4.1207, 3.8901, 0.463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.713296, 0.0083804, -0.0029339, 0.0010524, -0.00011307),
    4: (-12.74406, 0.00016003, 3.4612e-05, 7.8185e-07, -4.247e-08),
    6: (-19.18479, 0.005276, -7.1586e-05, 2.4015e-05, -9.754e-07),
}  # fmt: skip


def rows(d2, d4, d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (7.5862, 1.1, 1.58364),  # 1
        (2.2049, d2, None),
        (5.4069, 2.25, 1.49023),
        (-10.3207, d4, None),
        (5.1943, 1.65, 1.49023),  # 5
        (10.3105, d6, None),
        (-24.6432, 1.0, 1.84667),
        (2.9933, 3.0, 1.713),
        (-5.601, 2.0, None),
        (INF, 0.55, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088169A/embodiment-2")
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
