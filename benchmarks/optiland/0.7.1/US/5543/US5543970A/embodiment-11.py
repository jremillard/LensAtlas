"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.22 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d11, d15, d17
    1: (29.787, 1.4, 5.5, 6.0, 5.0, 8.464394),
    2: (16.964, 14.223, 1.627, 6.3, 8.573, 8.467013),
    3: (2.0, 29.186, 4.72, 6.3, 5.48, 8.467419),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00010808, 1.0462e-08, -1.9798e-08),
    11: (0.0, 3.3515e-05, -1.0359e-08, 1.8918e-10),
    13: (0.0, 7.2402e-05, -3.5959e-08, -1.9113e-09),
}  # fmt: skip


def rows(d4, d8, d9, d11, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (30.747, 1.5, 1.84666),  # 1
        (20.389, 1.4, None),
        (21.788, 5.1, 1.713),
        (2907.315, d4, None),
        (-76.763, 1.2, 1.7725),  # 5
        (8.645, 3.7, None),
        (66.615, 1.9, 1.84666),
        (-104.588, d8, None),
        (INF, d9, None),
        (19.372, 4.4, 1.7725),  # 10
        (-47.816, d11, None),
        (-32.457, 1.3, 1.84666),
        (16.739, 1.6, None),
        (21.89, 5.0, 1.713),
        (-15.813, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-11")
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
