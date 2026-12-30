"""Zoom lens, 7 elements, 38.7 to 103.2 mm, f/4.6 to 9.3. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (16.01, 7.803514),
    2: (8.47, 31.38478),
    3: (3.8, 70.2882),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.661857, 8.04694e-06, 7.08563e-10, 5.43693e-10, 1.44455e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (19.435, 2.29, 1.56185),  # 1
        (47.865, 1.66, None),
        (-18.087, 1.5, 1.883),
        (72.955, 1.27, None),
        (105.987, 5.0, 1.49336),  # 5
        (-20.603, 0.1, None),
        (31.127, 3.4, 1.48749),
        (-20.446, d8, None),
        (-49.361, 3.08, 1.54607),
        (-16.593, 2.41, None),  # 10
        (-15.94, 1.5, 1.755),
        (-128.425, 3.39, None),
        (-15.217, 1.5, 1.48749),
        (-38.014, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-5")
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
