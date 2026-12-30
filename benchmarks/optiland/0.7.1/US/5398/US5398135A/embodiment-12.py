"""Zoom lens, 7 elements, 38.7 to 103.2 mm, f/4.6 to 9.3. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (13.42, 8.538273),
    2: (7.47, 29.30743),
    3: (3.8, 63.4568),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.904722, 1.1846e-05, -2.34679e-08, -9.14164e-10, 5.69014e-11),
    9: (-171.9884, 2.85123e-05, 4.39322e-07, 9.72057e-09, -4.29254e-11),
    10: (-0.278111, 1.00929e-05, 4.48822e-08, -4.73245e-09, 1.07031e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (20.697, 2.43, 1.54814),  # 1
        (91.824, 1.48, None),
        (-17.979, 1.5, 1.883),
        (82.965, 1.21, None),
        (38.308, 3.43, 1.49831),  # 5
        (-26.287, 1.06, None),
        (47.224, 3.14, 1.497),
        (-17.474, d8, None),
        (-68.836, 3.82, 1.54072),
        (-16.286, 1.56, None),  # 10
        (-12.227, 1.5, 1.755),
        (-30.337, 2.64, None),
        (-12.26, 1.5, 1.497),
        (-78.656, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-12")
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
