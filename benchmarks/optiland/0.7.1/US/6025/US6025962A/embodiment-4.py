"""Zoom lens, 18 elements, 7.8 to 52.5 mm, f/3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d14, d19, d24, d31
    1: (0.7, 10.00001, 1.0, 9.27228, 20.99985),
    2: (19.99851, 1.00001, 14.09176, 1.5, 25.85951),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.8156e-05, 1.287e-07, -3.2011e-09, 1.4163e-11),
    31: (1.0, 4.0254e-05, -1.7463e-07, 1.7729e-09, -1.0187e-11),
}  # fmt: skip


def rows(d5, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (74.8142, 1.0, 1.804581),  # 1
        (29.4552, 10.0, 1.593189),
        (-534.6712, 0.05, None),
        (25.9415, 6.5, 1.772789),
        (65.6311, d5, None),  # 5
        (38.204, 1.2, 1.840421),
        (7.3562, 4.0, None),
        (-18.6604, 0.6, 1.796681),
        (31.5935, 0.05, None),
        (18.6012, 2.3, 1.740771),  # 10
        (-15.0747, 0.5, None),
        (-12.5393, 0.6, 1.796681),
        (39.551, 1.25, 1.860741),
        (464.2878, d14, None),
        (894.5325, 3.0, 1.61272),  # 15
        (-11.1768, 1.0, 1.772789),
        (-26.5149, 0.054, None),
        (40.4833, 2.0, 1.772789),
        (-33.172, d19, None),
        (-21.7501, 1.0, 1.713),  # 20
        (26.8789, 1.0, None),
        (18.6351, 0.8, 1.713),
        (10.7754, 3.5, 1.595071),
        (68.3527, d24, None),
        (31.2383, 2.9472, 1.713),  # 25
        (-58.8526, 0.1, None),
        (238.5897, 0.8, 1.804581),
        (13.0508, 4.0768, 1.593189),
        (267.5593, 0.1, None),
        (21.52, 3.8516, 1.603001),  # 30
        (-47.2216, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6025962A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_g1"] = focal_length(build(table[0:5], first=1))
out["f_g2"] = focal_length(build(table[5:14], first=6))
out["f_g3"] = focal_length(build(table[14:19], first=15))
out["f_g4"] = focal_length(build(table[19:24], first=20))
out["f_g5"] = focal_length(build(table[24:31], first=25))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
