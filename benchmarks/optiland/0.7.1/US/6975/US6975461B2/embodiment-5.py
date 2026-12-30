"""Zoom lens, 11 elements, 8.04 to 37.98 mm, f/2.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17, d21
    1: (0.6, 25.1, 8.44, 2.56, 0.7871163),
    2: (10.04, 12.25, 13.37, 2.52, 0.7889966),
    3: (14.2, 1.94, 22.34, 3.3, 0.7612526),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.00010366, 3.8203e-07, -7.0823e-08),
    12: (0.0, 1.3116e-05, 4.1745e-07, -6.6752e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (28.813, 1.0, 1.84666),  # 1
        (20.678, 3.58, 1.6968),
        (1446.857, d3, None),
        (92.353, 0.9, 1.883),
        (8.763, 3.43, None),  # 5
        (-18.852, 0.8, 1.7725),
        (120.327, 0.36, None),
        (22.787, 2.57, 1.80518),
        (-49.198, d9, None),
        (INF, 0.97, None),  # 10
        (13.052, 2.83, 1.58636),
        (-25.146, 0.1, None),
        (6.656, 2.8, 1.497),
        (11.622, 1.4, 1.84666),
        (4.942, d15, None),  # 15
        (17.34, 2.8, 1.58913),
        (-80.383, d17, None),
        (INF, 1.6, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6975461B2/embodiment-5")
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
