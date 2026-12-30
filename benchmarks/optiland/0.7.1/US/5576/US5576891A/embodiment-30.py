"""Zoom lens, 7 elements, 39.121 to 101.889 mm, f/4.6 to 8.9. Optiland 0.7.1.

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
    1: (15.98, 6.995605),
    2: (7.66, 30.78624),
    3: (2.5, 69.22964),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.23581, 6.59087e-06, -1.33076e-07, 3.42072e-09, -3.50817e-11),
    10: (0.60073, -1.02256e-05, -4.96667e-08, -7.41601e-10, 2.58173e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (15.368, 2.16, 1.56732),  # 1
        (30.65, 1.94, None),
        (-16.77, 1.5, 1.835),
        (14.901, 4.19, 1.58913),
        (-20.709, 0.57, None),  # 5
        (53.096, 3.5, 1.58313),
        (-17.851, 0.5, None),
        (INF, d8, None),
        (-103.576, 3.41, 1.70154),
        (-20.387, 2.4, None),  # 10
        (-13.836, 1.5, 1.7433),
        (-3240.648, 3.06, None),
        (-20.932, 1.8, 1.48749),
        (-43.398, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-30")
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
