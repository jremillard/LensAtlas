"""Zoom lens, 14 elements, 20.5 to 34 mm, f/2.85 to 2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d17, d26
    1: (17.80931, 1.80321, 9.14332, 38.597381),
    2: (1.49721, 9.93891, 1.00762, 50.219936),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.78e-06, 4.468e-09, -7.609e-12, 1.215e-14),
}  # fmt: skip


def rows(d8, d13, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (49.5289, 2.5, 1.77279),  # 1
        (19.4095, 13.0, None),
        (-82.4606, 2.0, 1.78797),
        (38.9679, 2.8, None),
        (153.9449, 4.0, 1.75692),  # 5
        (-153.9449, 0.2, None),
        (34.8138, 3.5, 1.75692),
        (51.6962, d8, None),
        (43.0163, 1.2, 1.71736),
        (22.359, 5.5, 1.5186),  # 10
        (-56.7508, 3.3043, None),
        (48.3572, 3.0, 1.713),
        (434.2482, d13, None),
        (INF, 1.8, None),
        (-63.7697, 1.2, 1.7481),  # 15
        (22.25, 4.0, 1.80518),
        (76.7021, d17, None),
        (28.7572, 3.0, 1.65844),
        (68.4386, 1.5, None),
        (67.8965, 2.0, 1.7847),  # 20
        (27.6436, 2.5, None),
        (2047.9031, 4.0, 1.79668),
        (-50.1414, 0.2, None),
        (105.9867, 8.0, 1.6228),
        (-20.35, 1.7, 1.86074),  # 25
        (-44.6298, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6320698B1/embodiment-2")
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
