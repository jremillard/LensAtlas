"""Zoom lens, 4 elements, 6.001 to 17.943 mm, f/3.08 to 5.23. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9
    1: (14.3857, 9.238),
    2: (4.7841, 14.0573),
    3: (1.6, 18.8752),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.00013164, 0.0),
    2: (0.0, -0.00053057, 3.3686e-05),
    3: (0.0, -0.00075233, 2.8971e-05),
    4: (0.0, -0.00051461, 1.211e-05),
    6: (0.0, -0.00041026, -5.9764e-05),
    7: (0.0, 0.0027551, 4.706e-05),
    8: (0.0, 0.01163, -3.4684e-05),
    9: (0.0, 0.0076508, 0.00012631),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-33.6563, 1.0, 1.7432),  # 1
        (6.2347, 1.4796, None),
        (8.8272, 1.6011, 1.82114),
        (18.7944, d4, None),
        (INF, -0.5, None),  # 5
        (4.6767, 2.0886, 1.497),
        (-6.7262, 0.7069, None),
        (-3.9732, 1.4401, 1.58393),
        (-9.3454, d9, None),
        (INF, 0.96, 1.54771),  # 10
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209296B2/example-3")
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
