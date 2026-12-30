"""Zoom lens, 21 elements, 12.8 to 67.4 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 26  # not given in the patent
EPD = 0.64  # no value depends on it

POSITIONS = {  # d13, d20, d22, d25, d41
    1: (1.783, 65.888, 8.988, 15.894, 11.97592),
    2: (49.089, 3.547, 13.522, 26.394, 11.97503),
    3: (62.937, 5.404, 9.817, 14.394, 11.97441),
}

ASPHERES = {  # surface: K, A4, A6, A8
    27: (0.0, 1.6906e-07, -2.3358e-10, 1.7495e-13),
}  # fmt: skip


def rows(d13, d20, d22, d25, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (339.738, 3.4, 1.62287),  # 1
        (108.122, 20.0, None),
        (-249.753, 2.5, 1.62287),
        (141.674, 1.0, None),
        (122.834, 8.0, 1.86954),  # 5
        (213.054, 8.782, None),
        (318.127, 3.3, 1.86954),
        (101.285, 23.5, 1.49926),
        (-151.087, 0.2, None),
        (128.047, 14.5, 1.62287),  # 10
        (-289.393, 0.2, None),
        (76.961, 11.0, 1.49926),
        (249.76, d13, None),
        (107.528, 1.2, 1.61992),
        (22.959, 11.2, None),  # 15
        (-115.19, 1.2, 1.65426),
        (49.661, 1.6, None),
        (35.54, 16.7, 1.6553),
        (-28.116, 1.2, 1.77651),
        (309.744, d20, None),  # 20
        (-43.137, 1.5, 1.77651),
        (-107.766, d22, None),
        (-71.854, 2.0, 1.80086),
        (-320.0, 4.5, 1.81267),
        (-50.789, d25, None),  # 25
        (58.324, 8.0, 1.55098),
        (-153.033, 10.0, None),
        (-45.245, 2.0, 1.72342),
        (146.257, 11.0, None),
        (217.601, 10.5, 1.5204),  # 30
        (-53.615, 0.2, None),
        (232.17, 7.0, 1.52037),
        (-111.303, 0.2, None),
        (137.366, 2.5, 1.81267),
        (38.126, 13.5, 1.48914),  # 35
        (-193.091, 0.2, None),
        (42.377, 8.5, 1.52037),
        (99.668, 5.0, None),
        (INF, 18.5, 1.51872),
        (INF, 50.5, 1.69978),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874231A/embodiment-2")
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
