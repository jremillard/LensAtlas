"""Zoom lens, 6 elements, 36.1 to 70.39 mm, f/3.89 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12
    1: (24.0, 47.929971),
    2: (9.99, 62.752699),
    3: (3.52, 76.100606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.133867, -2.02846e-05, 2.11427e-08, -1.51817e-10, -1.98018e-12),
    5: (0.0, 4.13664e-06, -1.2488e-08, 1.88973e-11, 1.22899e-12),
    12: (0.0, 5.35064e-05, -2.09562e-07, 1.25943e-08, -1.25794e-10),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (4280.532, 1.3, 1.97),  # 1
        (21.673, 0.1, 1.62524),
        (18.51, 5.03, None),
        (29.704, 2.6, 1.9211),
        (92.96, d5, None),  # 5
        (INF, 0.5, None),
        (17.964, 3.8, 1.6968),
        (-55.175, 3.0, None),
        (-30.992, 5.0, 1.84666),
        (89.999, 5.14, None),  # 10
        (110.771, 2.8, 1.58144),
        (-131.839, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7880976B2/embodiment-4")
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
print(json.dumps(out))
