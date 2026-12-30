"""Zoom lens, 7 elements, 39.144 to 101.899 mm, f/4.6 to 8.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.69, 7.004147),
    2: (7.55, 30.276329),
    3: (2.5, 67.860831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.4388, 4.76022e-06, -1.64739e-07, 4.38222e-09, -5.48323e-11),
    9: (-62.65354, 1.52319e-05, 1.76511e-07, -1.40022e-09, 1.54275e-11),
    10: (0.27526, -5.56274e-06, 7.50615e-08, -2.48742e-09, 1.65569e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (15.487, 2.18, 1.56732),  # 1
        (34.102, 1.43, None),
        (-17.955, 1.5, 1.835),
        (15.669, 3.58, 1.58913),
        (-21.711, 1.45, None),  # 5
        (59.65, 3.37, 1.58313),
        (-18.281, 0.5, None),
        (INF, d8, None),
        (-129.2, 3.33, 1.702),
        (-22.505, 2.64, None),  # 10
        (-13.068, 1.5, 1.7433),
        (-430.928, 2.5, None),
        (-24.78, 1.8, 1.48749),
        (-48.116, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-32")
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
