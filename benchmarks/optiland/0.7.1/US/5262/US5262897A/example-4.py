"""Zoom lens, 9 elements, 28.7 to 82 mm, f/4.5 to 7.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d15, d17
    1: (23.563, 0.92, 10.04037),
    2: (10.515, 12.861, 9.000196),
    3: (1.0, 23.988, 19.48911),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.0635e-05, 2.3273e-08, 4.7073e-11),
    13: (0.0, 2.1333e-05, 7.2304e-09, -2.4293e-12),
}  # fmt: skip


def rows(d4, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-118.4316, 1.804, 1.83481),  # 1
        (19.1453, 3.013, None),
        (29.9051, 5.0, 1.72825),
        (-1886.6195, d4, None),
        (19.1711, 3.5, 1.58313),  # 5
        (-29.3131, 1.5, 1.80518),
        (-69.6547, 1.0, None),
        (INF, 1.0, None),
        (17.4853, 4.036, 1.49831),
        (-24.6204, 2.0191, 1.83481),  # 10
        (44.0568, 5.8025, None),
        (-268.2378, 3.0, 1.5927),
        (-32.4737, 9.5589, None),
        (-9.7335, 1.0, 1.72916),
        (-29.4775, d15, None),  # 15
        (-65.3015, 4.5, 1.6228),
        (-30.178, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5262897A/example-4")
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
