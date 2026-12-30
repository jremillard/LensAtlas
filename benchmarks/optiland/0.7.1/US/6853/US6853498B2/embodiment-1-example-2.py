"""Zoom lens for a digital camera, 4.9-9.91 mm, embodiment 1, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (17.01, 4.15, 2.3, 0.53),
    2: (8.01, 6.05, 2.88, 0.53),
    3: (5.04, 8.79, 2.14, 0.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (165.74698, 0.000715252, -2.59764e-05, 1.55316e-06, -4.74677e-08),
    4: (-95.034438, -0.000384874, 6.76731e-06, -1.85846e-07, -1.62344e-08),
    9: (43.188524, 0.00175293, -0.000241048, 8.51421e-05, -1.33531e-05),
    10: (2.30074, -0.00117897, -0.000161996, 8.03407e-06, 2.0527e-06),
    11: (-8.036806, -0.00785501, 0.00058678, -5.9076e-05, 3.36693e-06),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-45.441, 0.8, 1.62041),  # 1
        (5.827, 1.55, None),
        (59.089, 2.4, 1.607),
        (-26.514, d4, None),
        (INF, 1.1, None),  # 5
        (4.815, 3.3, 1.60311),
        (-10.018, 0.23, None),
        (-8.713, 1.2, 1.607),
        (15.985, d9, None),
        (-6.7, 1.22, 1.5247),  # 10
        (-5.029, d11, None),
        (INF, 1.13, 1.5168),
        (INF, 1.33, None),
        (INF, 0.8, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853498B2/embodiment-1-example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
