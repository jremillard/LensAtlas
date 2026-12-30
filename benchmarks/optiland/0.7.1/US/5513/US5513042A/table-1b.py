"""Camera lens with an inserted wide-angle converter, 24.7 mm f/8.2, f/8.2. Optiland 0.7.1.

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

POSITIONS = {  # d14
    1: (11.80113,),
    2: (13.87178,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (8393.0, 0.0001893, -0.0002092, 4.119e-05, -2.961e-06),
    13: (0.2866, -0.0003741, 1.574e-05, -3.192e-07, -9.25e-09),
    14: (-0.1169, -0.0002243, 3.084e-06, -7.35e-08, -1.943e-10),
}  # fmt: skip


def rows(d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (9.033, 1.976, 1.734),  # 1
        (16.448, 0.966, None),
        (-21.61, 0.8, 1.84666),
        (90.55, 1.272, None),
        (28.794, 1.69, 1.8045),  # 5
        (-23.782, 0.5, None),
        (INF, 0.5, None),
        (INF, 0.727, None),
        (-29.014, 1.225, 1.883),
        (-8.468, 0.1, None),  # 10
        (-9.466, 0.8, 1.585),
        (251.752, 3.291, None),
        (-6.208, 2.0, 1.49154),
        (-10.925, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513042A/table-1b")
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
