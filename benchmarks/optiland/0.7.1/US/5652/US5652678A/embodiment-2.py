"""Zoom lens, 9 elements, 28.8 to 68 mm, f/3.6 to 4.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16
    1: (42.961, 40.895525),
    2: (3.235, 71.335969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.869e-06, 4.974e-09, 1.8843e-11, 4.6657e-14),
    4: (0.0, 7.869e-06, 4.974e-09, 1.8843e-11, 4.6657e-14),
}  # fmt: skip


def rows(d7, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (170.105, 1.8, 1.77279),  # 1
        (22.643, 5.8, None),
        (66.081, 0.03, 1.49712),
        (66.081, 1.97, 1.50137),
        (28.484, 4.1, None),  # 5
        (34.056, 5.4, 1.68893),
        (167.762, d7, None),
        (38.648, 4.0, 1.48749),
        (-99.695, 0.1, None),
        (29.616, 3.1, 1.48749),  # 10
        (63.582, 0.1, None),
        (20.736, 5.5, 1.4645),
        (-86.892, 7.1, 1.80384),
        (16.37, 2.5, None),
        (167.074, 3.0, 1.56732),  # 15
        (-37.834, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5652678A/embodiment-2")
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
