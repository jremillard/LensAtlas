"""Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17, d26
    1: (13.385, 5.196, 19.985, 3.105, 17.453),
    2: (6.889, 9.425, 16.111, 9.247, 17.52596),
    3: (2.4, 15.039, 11.693, 12.539, 17.55995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 3.571e-06, 3.179e-09, 6.193e-12, -6.492e-15),
}  # fmt: skip


def rows(d6, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (636.0449, 4.9, 1.74077),  # 1
        (-100.693, 0.2, None),
        (231.901, 2.0, 1.48749),
        (27.025, 11.1, None),
        (-27.333, 2.0, 1.48749),  # 5
        (-402.134, d6, None),
        (108.628, 5.4, 1.72916),
        (-66.366, 0.2, None),
        (52.332, 8.9, 1.72916),
        (-29.9, 2.0, 1.80518),  # 10
        (-105.002, 0.2, None),
        (INF, d12, None),
        (-50.685, 4.1, 1.84666),
        (-27.855, 2.0, 1.56883),
        (51.769, d15, None),  # 15
        (-362.738, 4.5, 1.60311),
        (-50.636, d17, None),
        (-33.48557, 2.0, 1.84666),
        (49.881, 9.1, 1.62041),
        (-88.841, 0.4, None),  # 20
        (-616.017, 5.9, 1.62041),
        (-76.275, 0.2, None),
        (174.825, 10.5, 1.80518),
        (-63.172, 0.0, None),
        (INF, 44.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075653A/lens-table-8")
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
