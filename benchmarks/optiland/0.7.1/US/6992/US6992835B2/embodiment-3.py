"""Zoom lens, 7 elements, 5.25 to 14.86 mm, f/2.85 to 5.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d17
    1: (11.274, 4.529, 1.000643),
    2: (4.405, 8.154, 1.002295),
    3: (0.3, 14.286, 1.003936),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000906899, -6.40632e-05, 4.35915e-06, -9.25116e-08),
    4: (0.0, 0.000572459, -6.87373e-05, 4.72822e-06, -1.21438e-07),
    7: (0.0, -0.000471918, 2.27421e-06, -2.90975e-06, 7.7903e-07),
    8: (0.0, 0.000552389, 4.85357e-06, -1.80632e-06, 1.10846e-06),
    12: (0.0, -0.000910051, 6.96968e-05, -4.94248e-06, 1.3528e-07),
}  # fmt: skip


def rows(d6, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (43.798, 0.55, 1.835),  # 1
        (6.071, 1.597, None),
        (114.492, 1.0, 1.5247),
        (17.746, 0.6, None),
        (10.86, 1.8, 1.84666),  # 5
        (34.943, d6, None),
        (5.768, 1.985, 1.5247),
        (-20.077, 0.1, None),
        (5.717, 1.575, 1.755),
        (-9.506, 0.5, 1.68893),  # 10
        (3.194, d11, None),
        (32.463, 2.0, 1.5247),
        (-10.11, 1.3, None),
        (INF, 0.7, 1.5168),
        (INF, 0.6, None),  # 15
        (INF, 0.5, 1.56883),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6992835B2/embodiment-3")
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
