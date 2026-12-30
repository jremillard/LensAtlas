"""Zoom lens, 13 elements, 24.7 to 116.999 mm, f/3.64 to 5.71. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d19, d23
    1: (47.876, 0.4945, 19.158, 37.872569),
    2: (17.1232, 7.9384, 10.9444, 56.352189),
    3: (0.7618, 26.6382, 0.4381, 93.508907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.932e-06, -7.413e-09, 9.211e-12, -1.43e-14),
    20: (0.0, -1.262e-05, -4.082e-10, -9.722e-11, 2.199e-13),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-185.4736, 1.7, 1.744),  # 1
        (29.0248, 4.8095, None),
        (52.771, 6.5, 1.80518),
        (-185.942, 1.5, 1.62041),
        (37.366, d5, None),  # 5
        (40.9787, 1.0, 1.80518),
        (26.5733, 5.4843, 1.48749),
        (-946.8218, 0.1, None),
        (43.5588, 6.6185, 1.48749),
        (-37.4191, 1.0, 1.8306),  # 10
        (-102.2475, 0.1, None),
        (37.0885, 3.8492, 1.62041),
        (-2401.0895, d13, None),
        (INF, 1.5, None),
        (-313.1685, 3.027, 1.7552),  # 15
        (-27.1198, 1.0, 1.51454),
        (55.5144, 1.6638, None),
        (-50.6068, 1.0, 1.744),
        (209.4798, d19, None),
        (81.0024, 5.0, 1.48749),  # 20
        (-23.8966, 1.335, None),
        (-20.6375, 1.5, 1.80518),
        (-32.4297, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585970A/embodiment-8")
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
