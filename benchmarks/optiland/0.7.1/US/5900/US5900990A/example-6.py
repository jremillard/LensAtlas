"""Zoom lens, 4 elements, 36.05 to 102.8 mm, f/4.6 to 9.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (18.495, 5.647334),
    2: (9.559, 28.32521),
    3: (4.275, 66.55934),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, -0.00015858204, 0.0, -8.1657214e-07, 0.0, 3.7509731e-09, 0.0, 4.5036176e-11, 0.0, -1.8753427e-12, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0, -0.00012162416, 0.0, -7.2785983e-07, 0.0, 2.2702527e-08, 0.0, -1.949073e-10, 0.0, -1.030008e-12, 0.0, 3.0842552e-15, 0.0, 0.0),
    5: (0.0, -0.00027877733, 0.00019040225, -4.010125e-05, 4.8439051e-06, 9.4745787e-08, -4.6109612e-08, -7.2220467e-10, 3.166118e-10, 7.1756035e-12, -1.7834296e-12, 3.3841061e-16, 5.936587e-16, 9.7281019e-17, 1.16619e-17),
    6: (0.0, -0.00030124288, 0.00010251088, -1.354264e-05, -2.5884745e-07, 4.3681722e-08, 5.4232429e-08, -7.9162069e-09, 1.9583317e-11, 3.4849603e-11, -4.356407e-13, -7.3742945e-14, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (27.316, 2.5, 1.84506),  # 1
        (18.179, 4.4, None),
        (70.772, 4.9, 1.51823),
        (-13.396, d4, None),
        (-36.674, 3.3, 1.5251),  # 5
        (-22.729, 4.88, None),
        (-11.301, 1.0, 1.713),
        (-47.101, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5900990A/example-6")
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
