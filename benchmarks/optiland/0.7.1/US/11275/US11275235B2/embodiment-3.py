"""Zoom lens, 23 elements, 19.01 to 50 mm, f/2.05 to 2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26
EPD = 0.95  # no value depends on it

POSITIONS = {  # d15, d19, d22, d25
    1: (1.0, 1.5, 27.5, 27.91),
    2: (22.97, 2.64, 13.51, 18.79),
    3: (34.8, 3.25, 18.45, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.99543e-07, -4.23132e-10, 1.74537e-12, -4.1494e-15, 4.33495e-18, -1.70597e-21),
    8: (0.0, 6.12291e-07, -7.29258e-10, 1.92195e-12, -5.16966e-15, 6.0423e-18, -2.69169e-21),
    16: (0.0, 1.4578e-06, -4.10566e-09, 2.36909e-11, -8.73777e-14, 3.20798e-17, 1.79913e-19),
    27: (0.0, -2.33722e-06, -5.66701e-10, 8.46314e-14, -3.19509e-15, 3.87617e-18, 0.0),
}  # fmt: skip


def rows(d15, d19, d22, d25):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (93.101, 3.0, 2.001),  # 1
        (32.26, 16.93, None),
        (-55.155, 2.0, 1.6968),
        (-15122.578, 0.08, None),
        (70.58, 3.9, 1.76182),  # 5
        (134.561, 2.0, None),
        (205.012, 7.15, 1.43875),
        (-85.702, 5.05, None),
        (73.216, 1.47, 1.9326),
        (42.477, 10.9, 1.43385),  # 10
        (-293.664, 0.08, None),
        (416.378, 4.03, 1.694),
        (-181.736, 1.0, None),
        (101.363, 5.91, 1.816),
        (-188.758, d15, None),  # 15
        (43.942, 0.92, 1.6968),
        (20.682, 8.73, None),
        (-35.028, 0.7, 1.456),
        (50.32, d19, None),
        (56.865, 0.7, 1.85896),  # 20
        (26.177, 6.07, 2.001),
        (274.056, d22, None),
        (-60.11, 0.7, 2.001),
        (90.823, 5.21, 1.85896),
        (-77.459, d25, None),  # 25
        (INF, 1.01, None),
        (36.17, 6.46, 1.883),
        (871.057, 0.5, None),
        (56.748, 7.13, 1.69895),
        (-52.463, 1.27, 1.911),  # 30
        (38.232, 0.5, None),
        (28.563, 7.17, 1.43385),
        (-156.554, 0.5, None),
        (34.747, 0.73, 2.00069),
        (18.125, 9.31, 1.43385),  # 35
        (-113.085, 21.13, None),
        (-21.256, 1.33, 2.0052),
        (22.694, 6.7, 2.001),
        (-71.707, 0.5, None),
        (53.744, 3.0, 2.00272),  # 40
        (46925.727, 13.38, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11275235B2/embodiment-3")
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
