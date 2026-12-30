"""Zoom lens, 7 elements, 39.151 to 101.901 mm, f/4.6 to 9.2. Optiland 0.7.1.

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
    1: (16.27, 7.765538),
    2: (7.77, 32.552617),
    3: (2.5, 72.552222),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.13335, 8.41416e-06, 1.69615e-07, 2.1728e-09, 1.09826e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.487, 2.0, 1.62004),  # 1
        (34.505, 1.86, None),
        (-16.948, 1.5, 1.883),
        (29.671, 0.1, None),
        (29.521, 4.72, 1.58913),  # 5
        (-20.948, 0.1, None),
        (44.524, 3.95, 1.48749),
        (-15.815, 0.5, None),
        (INF, d9, None),
        (-42.67, 2.85, 1.7859),  # 10
        (-19.485, 2.33, None),
        (-18.058, 1.5, 1.713),
        (-337.171, 3.82, None),
        (-15.598, 1.5, 1.48749),
        (-42.133, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-3")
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
