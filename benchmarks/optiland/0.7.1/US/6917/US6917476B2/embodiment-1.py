"""Zoom lens, 6 elements, 6 to 17.2 mm, f/2.7 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (20.28, 2.5, 0.001485),
    2: (11.3, 5.62, 0.003694),
    3: (2.75, 14.15, 0.004021),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -9.5196e-05, 1.5e-06, 6.3042e-08),
    4: (0.0, -0.00023511, 2.9362e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (153.464, 0.8, 1.83481),  # 1
        (8.401, 2.11, None),
        (23.276, 2.7, 1.82529),
        (-344.546, d4, None),
        (INF, 0.7, None),  # 5
        (14.019, 1.97, 1.72916),
        (-24.443, 0.1, None),
        (5.308, 2.83, 1.48749),
        (-9.64, 1.8, 1.64769),
        (3.699, d10, None),  # 10
        (17.793, 2.5, 1.6968),
        (-18.179, 3.2, None),
        (INF, 2.01, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917476B2/embodiment-1")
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
