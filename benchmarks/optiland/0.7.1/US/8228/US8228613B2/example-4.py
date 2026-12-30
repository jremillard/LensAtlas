"""Projection zoom lens, 15 elements, 9.77 to 12.55 mm, f/1.7 to 1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 0.49  # no value depends on it

POSITIONS = {  # d10, d14, d18, d26, d30
    1: (21.023, 7.398, 7.356, 0.5, 0.1094493),
    2: (15.752, 10.257, 4.412, 5.843, 0.07112169),
    3: (12.483, 12.964, 1.0, 9.84, 0.04273145),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.0971089e-05, -1.1388973e-08, 1.0761899e-11, -5.7168138e-15, 1.4813578e-18),
    2: (0.0, 8.4521747e-06, -1.2723925e-08, 8.7750655e-12, -4.1195975e-15, 8.5365947e-19),
    9: (0.0, -2.5423272e-05, 3.5322947e-08, -2.4040329e-11, -2.8386416e-13, 8.4600663e-16),
    10: (0.0, -2.6418329e-05, 3.5829905e-08, -6.2485432e-11, -1.6291137e-13, 7.9802341e-16),
}  # fmt: skip


def rows(d10, d14, d18, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (227.6009, 5.8, 1.491),  # 1
        (53.2898, 17.672, None),
        (277.9984, 1.64, 1.7859),
        (20.3011, 12.08, None),
        (-57.183, 1.617, 1.48749),  # 5
        (49.5603, 1.983, None),
        (104.483, 3.898, 1.834),
        (-106.9864, 2.46, None),
        (50.7263, 3.4, 1.491),
        (36.7131, d10, None),  # 10
        (48.2046, 4.823, 1.83481),
        (-147.5374, 0.451, None),
        (51.2213, 2.92, 1.74077),
        (127.4922, d14, None),
        (-97.8312, 1.4, 1.713),  # 15
        (23.8908, 0.112, None),
        (25.2796, 3.452, 1.48749),
        (-130.1543, d18, None),
        (41.6582, 1.14, 1.84666),
        (23.7308, 0.723, None),  # 20
        (50.0057, 10.286, 1.48749),
        (-13.7027, 1.64, 1.834),
        (105.9616, 5.96, 1.497),
        (-28.6139, 0.2, None),
        (180.6368, 6.836, 1.497),  # 25
        (-24.2011, d26, None),
        (52.3339, 3.728, 1.83481),
        (-1317.8137, 12.74, None),
        (INF, 25.5, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228613B2/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
