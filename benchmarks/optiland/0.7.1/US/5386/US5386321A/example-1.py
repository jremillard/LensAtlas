"""Zoom lens, 5 elements, 39 to 58.1 mm, f/5.4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (13.2998, 9.884378),
    2: (7.6375, 21.127875),
    3: (3.0022, 34.83972),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (6.3423, -0.00018567, -3.4568e-06, -4.2417e-07, 2.2258e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (13.8017, 3.0, 1.49216),  # 1
        (13.6639, 2.0, None),
        (INF, 1.8, None),
        (-28.0821, 1.499, 1.68893),
        (133.4203, 0.869, None),  # 5
        (52.447, 3.499, 1.6516),
        (-14.0091, d7, None),
        (-23.674, 2.998, 1.53256),
        (-19.081, 6.82, None),
        (-16.796, 1.6, 1.60729),  # 10
        (-140.712, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5386321A/example-1")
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
