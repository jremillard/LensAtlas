"""Zoom lens, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (6.9158, 6.4594, 6.477),
    2: (1.0, 1.1, 31.065),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-50.6333532015, 0.0003146318551797, -5.967783187191e-06, 1.260235154036e-07, -1.304992173681e-09),
    15: (0.0, 1.29862813154e-05, -1.756483082906e-07, 1.366696885687e-09, -8.671899517115e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 1.5, 1.734),  # 1
        (21.471, 3.6, None),
        (44.36, 4.31, 1.84666),
        (-177.735, d4, None),
        (INF, 1.24, None),  # 5
        (19.399, 6.74, 1.56907),
        (-10.661, 0.8, 1.81474),
        (29.196, 0.71, None),
        (-43.933, 1.16, 1.7995),
        (-98.728, 0.3, None),  # 10
        (-39.354, 1.75, 1.757),
        (-15.907, 0.1, None),
        (66.193, 1.0, 1.84666),
        (23.204, 7.88, 1.744),
        (-15.849, d15, None),  # 15
        (-41.877, 2.5, 1.84666),
        (-20.67, 0.1, None),
        (-48.546, 1.5, 1.835),
        (52.874, 6.57, None),
        (-11.942, 1.5, 1.7725),  # 20
        (-34.501, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793534A/embodiment-1")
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
