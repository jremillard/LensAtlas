"""Zoom lens, 7 elements, 39.133 to 101.742 mm, f/4.6 to 9.2. Optiland 0.7.1.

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
    1: (16.51, 7.277301),
    2: (7.86, 31.997874),
    3: (2.5, 71.823822),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.85517, -5.32884e-06, 5.51716e-08, -6.57451e-10, 4.62473e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (17.895, 2.06, 1.60342),  # 1
        (36.725, 2.06, None),
        (-15.791, 1.5, 1.883),
        (21.788, 5.0, 1.58913),
        (-16.774, 0.36, None),  # 5
        (51.723, 3.38, 1.58913),
        (-21.733, 0.5, None),
        (INF, d8, None),
        (-59.436, 2.86, 1.702),
        (-21.012, 2.61, None),  # 10
        (-18.787, 1.5, 1.7725),
        (-789.791, 3.62, None),
        (-17.054, 1.8, 1.48749),
        (-41.127, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-13")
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
