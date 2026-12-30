"""Zoom lens, 15 elements, 9.1 to 71.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.45  # no value depends on it

POSITIONS = {  # d7, d13, d17, d29
    1: (1.5, 18.3861, 17.8087, 13.895534),
    2: (19.9393, 2.298, 15.4575, 13.895545),
    3: (29.8404, 6.7145, 1.2, 13.859672),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 3.1322e-05, 1.1608e-07),
    19: (0.0, -4.093e-05, -5.4779e-07),
    22: (0.0, -7.4567e-05, 2.6627e-07),
    25: (0.0, 5.8984e-05, 6.2966e-07),
}  # fmt: skip


def rows(d7, d13, d17, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (87.5699, 1.9, 1.84666),  # 1
        (52.5224, 6.0, 1.48749),
        (286.3686, 0.1, None),
        (55.0921, 5.2, 1.497),
        (-3155.7128, 0.1, None),  # 5
        (34.6968, 4.1044, 1.497),
        (73.0856, d7, None),
        (80.4134, 1.0, 1.741),
        (12.1471, 5.1, None),
        (-187.9869, 1.0, 1.741),  # 10
        (26.8725, 0.2, None),
        (18.9675, 3.2042, 1.78472),
        (161.1782, d13, None),
        (-15.7363, 1.0, 1.497),
        (45.3666, 0.5, None),  # 15
        (-211.5343, 1.4, 1.74077),
        (-63.4673, d17, None),
        (INF, 1.0, None),
        (13.559, 4.2, 1.618),
        (-19.6267, 0.8, 1.6668),  # 20
        (-143.1055, 0.1, None),
        (16.4577, 2.4876, 1.618),
        (-75.5136, 0.1, None),
        (17.8448, 1.3774, 1.6727),
        (8.6379, 2.4661, None),  # 25
        (30.3018, 1.0, 1.7847),
        (16.1955, 2.498, None),
        (-87.9256, 1.6, 1.618),
        (-18.2255, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5627682A/embodiment-2")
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
