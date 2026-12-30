"""Zoom lens, 10 elements, 1 to 2.84957 mm, f/2.729 to 4.049. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d15, d19
    1: (3.98366, 0.35397, 0.389),
    2: (1.76458, 1.30802, 0.389),
    3: (0.67254, 2.64587, 0.389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (99.0, 0.0849548, 0.0143943, -0.00244002, 0.0925524),
}  # fmt: skip


def rows(d5, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (4.88942, 0.1947, 1.8061),  # 1
        (1.5708, 0.5133, None),
        (-7.3822, 0.177, 1.5168),
        (1.5361, 0.4602, 1.84666),
        (4.0004, d5, None),  # 5
        (INF, 0.1416, None),
        (5.7721, 0.2832, 1.835),
        (-12.0993, 0.0177, None),
        (1.9667, 0.9912, 1.67003),
        (-2.5205, 0.9735, 1.84666),  # 10
        (1.5044, 0.2655, None),
        (15.9309, 0.2832, 1.72342),
        (-6.5485, 0.0885, None),
        (2.0489, 0.354, 1.702),
        (15.5822, d15, None),  # 15
        (13.5012, 0.2655, 1.6935),
        (-8.1275, 0.177, None),
        (INF, 0.5841, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124984A/embodiment-5")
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
