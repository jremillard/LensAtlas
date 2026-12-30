"""Zoom lens, 7 elements, 39.107 to 101.658 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.49, 7.326921),
    2: (7.85, 31.993385),
    3: (2.5, 71.697616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.48075, 6.55255e-06, -7.08462e-08, 3.17325e-09, 1.96026e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (19.007, 2.1, 1.56732),  # 1
        (49.557, 1.76, None),
        (-15.841, 1.5, 1.835),
        (16.644, 0.1, None),
        (15.838, 5.0, 1.58913),  # 5
        (-17.255, 0.6, None),
        (65.892, 3.44, 1.58313),
        (-21.7, 0.5, None),
        (INF, d9, None),
        (-49.92, 2.78, 1.70154),  # 10
        (-20.647, 2.97, None),
        (-18.013, 1.5, 1.7433),
        (-432.626, 3.25, None),
        (-18.814, 1.8, 1.5168),
        (-44.515, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-8")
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
