"""Projection television lens fully corrected for color, 6 lenses, f = 89.4 mm. Optiland 0.7.1.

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

POSITIONS = {  # d10
    1: (40.2,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.3258, -3.0278e-07, -3.9696e-10, 6.5578e-13, -5.4355e-16, 2.2972e-19, -4.5485e-23),
    2: (0.0, 5.0238e-07, 2.9645e-10, -1.9419e-13, 1.5207e-16, -1.4647e-19, 3.5404e-23),
    3: (0.0, 3.3721e-07, -1.1255e-10, -6.7345e-14, -2.3116e-17, -5.7597e-21, 5.9609e-24),
    4: (0.0, 4.5051e-07, -3.9788e-12, 1.5672e-13, 4.4925e-17, 3.6143e-20, -1.1782e-23),
    7: (0.0, -1.7777e-07, 1.4069e-09, -7.7347e-13, 2.9025e-16, -6.9186e-20, 3.5744e-24),
    8: (0.0, 1.3689e-06, 1.3175e-09, -5.0402e-13, -1.9391e-16, 3.5271e-19, -5.3285e-23),
    9: (0.0, 1.6754e-06, -3.9851e-10, 2.8977e-13, -2.952e-16, 2.0386e-19, 4.4467e-23),
    10: (0.0, 3.3475e-07, -1.6086e-10, 1.1848e-13, -6.0788e-17, -6.6995e-20, 8.2357e-23),
    11: (0.0, 6.1205e-06, 5.3626e-09, -3.5544e-12, 6.397e-16, 2.982e-19, -1.0191e-22),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (74.2416, 17.5, 1.49354),  # 1
        (1890.729, 6.3993, None),
        (-353.7105, 6.0, 1.59495),
        (168.5545, 7.975, None),
        (76.7012, 29.5, 1.59142),  # 5
        (-102.6833, 0.45, None),
        (-140.5109, 6.0, 1.59495),
        (2405.577, 1.8204, None),
        (3614.154, 13.0, 1.49354),
        (-107.5106, d10, None),  # 10
        (-54.2507, 5.0, 1.49354),
        (-52.0, 5.0, 1.433),
        (INF, 13.1, 1.566),
        (-350.0, -0.0007, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4963007A/table-2")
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
print(json.dumps(out))
