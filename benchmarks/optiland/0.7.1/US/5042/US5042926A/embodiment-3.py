"""Zoom lens, 11 elements, 30.943 to 101.998 mm, f/2.97 to 7.73. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d20
    1: (18.437, 12.662, 2.202097),
    2: (13.228, 12.265, 4.669743),
    3: (7.711, 4.184, 28.384637),
    4: (0.728, 1.076, 58.457236),
}

ASPHERES = {  # surface: K, A6, A8
    15: (0.0, -3.56724e-09, -2.80937e-10),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-63.0, 1.6, 1.6968),  # 1
        (21.715, 1.3, None),
        (23.58, 3.4, 1.64769),
        (192.9, d4, None),
        (23.584, 3.0, 1.6968),  # 5
        (-46.0, 1.2, 1.84666),
        (-107.601, 1.7, None),
        (17.151, 2.2, 1.58913),
        (91.075, 0.9, None),
        (-58.315, 4.2, 1.834),  # 10
        (15.287, 0.9, None),
        (30.694, 3.2, 1.58913),
        (-24.511, d13, None),
        (-52.789, 4.0, 1.5927),
        (-17.689, 1.5, None),  # 15
        (-19.616, 1.6, 1.713),
        (-78.448, 4.6, None),
        (-16.143, 1.4, 1.7725),
        (-80.432, 3.0, 1.72825),
        (-33.488, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042926A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
