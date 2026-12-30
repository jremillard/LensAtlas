"""Zoom lens, 10 elements, 1 to 2.86677 mm, f/2.4 to 3.688. Optiland 0.7.1.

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
    1: (3.34451, 0.5059, 0.472),
    2: (1.57013, 1.45846, 0.473),
    3: (0.5056, 3.09677, 0.473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 0.0623627, -0.0209, 0.071949, -0.0719555),
}  # fmt: skip


def rows(d5, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (3.7457, 0.1855, 1.8061),  # 1
        (1.467, 0.4806, None),
        (-6.8997, 0.1686, 1.5168),
        (1.3998, 0.5059, 1.84666),
        (3.3776, d5, None),  # 5
        (INF, 0.1686, None),
        (5.4012, 0.3035, 1.8061),
        (-30.2602, 0.0169, None),
        (1.5945, 0.8432, 1.67003),
        (-2.142, 0.6661, 1.84666),  # 10
        (1.3151, 0.2024, None),
        (-288.0907, 0.2951, 1.80518),
        (-5.2404, 0.1349, None),
        (2.0334, 0.3879, 1.835),
        (10.7212, d15, None),  # 15
        (18.7674, 0.3204, 1.66547),
        (-3.7127, 0.1686, None),
        (INF, 0.6239, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124984A/embodiment-6")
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
