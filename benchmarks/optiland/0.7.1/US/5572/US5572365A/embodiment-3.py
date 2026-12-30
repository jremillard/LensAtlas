"""Zoom lens, 10 elements, 39.3 to 130 mm, f/4 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17, d19
    1: (2.69, 14.66, 0.7, 9.037476),
    2: (10.23, 7.11, 6.02, 24.705809),
    3: (15.46, 1.89, 24.92, 47.608094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.3919e-05, 5.3053e-08, -2.2544e-10, 0.0),
    14: (0.0, 5.018e-05, 1.0199e-08, 1.6505e-10, -1.8065e-12),
}  # fmt: skip


def rows(d4, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-35.619, 1.4, 1.84666),  # 1
        (-44.207, 0.1, None),
        (40.948, 3.36, 1.48749),
        (-63.617, d4, None),
        (-16.878, 1.4, 1.7725),  # 5
        (21.666, 2.23, 1.80518),
        (45.29, 0.2, None),
        (20.528, 1.4, 1.68893),
        (11.947, 4.45, 1.58913),
        (-73.237, 0.2, None),  # 10
        (50.577, 3.41, 1.5924),
        (-18.709, 0.9, None),
        (INF, d13, None),
        (-158.193, 3.02, 1.58547),
        (-28.623, 3.37, None),  # 15
        (-12.699, 1.5, 1.7725),
        (177.098, d17, None),
        (50.479, 2.0, 1.80518),
        (59.769, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572365A/embodiment-3")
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
