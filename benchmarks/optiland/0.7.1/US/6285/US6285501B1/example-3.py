"""Zoom lens, 12 elements, 7.68 to 61.1 mm, f/2.76 to 2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d7, d10, d16, d21
    1: (1.0, 6.5, 27.02591, 16.98186, 12.37145),
    2: (9.92095, 14.0, 10.60496, 11.4941, 17.58385),
    3: (22.90002, 8.60227, 3.02362, 14.13713, 15.1039),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.3249e-05, 2.7525e-08, -1.2317e-09, 3.2298e-12),
    18: (0.0, 2.9747e-05, -7.2779e-08, -7.6127e-11, 5.3172e-12),
}  # fmt: skip


def rows(d5, d7, d10, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (72.4877, 1.5, 1.860741),  # 1
        (37.9615, 8.0, 1.603001),
        (-235.8323, 0.5, None),
        (30.5625, 5.7452, 1.6968),
        (88.5963, d5, None),  # 5
        (-87.2898, 1.2, 1.58913),
        (8.9513, d7, None),
        (-24.2898, 1.5, 1.723421),
        (10.0575, 3.4086, 1.860741),
        (70.4631, d10, None),  # 10
        (INF, 1.0, None),
        (16.806, 3.0, 1.5168),
        (-11.4954, 0.8, 1.744),
        (-14.4175, 1.2, None),
        (-13.1313, 2.0, 1.744),  # 15
        (-35.8019, d16, None),
        (20.6744, 5.9965, 1.5168),
        (-86.3505, 0.1042, None),
        (23.9343, 4.9944, 1.5168),
        (-17.3273, 2.5, 1.860741),  # 20
        (-92.2689, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285501B1/example-3")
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
