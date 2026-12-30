"""Zoom lens, 10 elements, 1.46 to 2.42 mm, f/1.98 to 2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.073  # no value depends on it

POSITIONS = {  # d8, d20
    1: (12.88, 1.36),
    2: (5.62, 2.14),
    3: (1.25, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.42649e-05, 5.5303e-09, 4.42439e-14, -3.92522e-25),
    2: (0.0, -1.40515e-05, -2.71675e-08, 2.65497e-20, 0.0),
    10: (0.0, -0.000317879, 8.90059e-06, -5.18004e-08, 0.0),
    11: (0.0, 6.66133e-05, 4.69466e-06, 5.78842e-08, 0.0),
    19: (0.0, -9.64488e-05, -4.52675e-08, 2.79924e-21, 0.0),
    20: (0.0, 0.00072178, 5.46851e-05, 1.52312e-07, -1.05963e-10),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (48.67, 2.03, 1.7738),  # 1
        (15.145, 3.71, None),
        (25.025, 2.67, 1.883),
        (6.598, 6.13, None),
        (-13.823, 7.11, 1.9591),  # 5
        (-12.862, 1.06, None),
        (-10.254, 2.54, 1.6968),
        (-34.468, d8, None),
        (INF, 0.0, None),
        (-17.2, 4.32, 1.5533),  # 10
        (-12.356, 0.51, None),
        (12.349, 4.32, 1.804),
        (-35.019, 2.49, None),
        (16.997, 0.89, 1.9229),
        (5.28, 1.65, 1.5952),  # 15
        (10.022, 0.29, None),
        (6.53, 2.6, 1.497),
        (-16.076, 0.18, None),
        (27.266, 1.13, 1.5533),
        (40.47, d20, None),  # 20
        (INF, 1.78, 1.5163),
        (INF, 0.66, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10120171B2/embodiment-2")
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
