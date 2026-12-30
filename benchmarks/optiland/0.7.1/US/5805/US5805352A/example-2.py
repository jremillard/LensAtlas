"""Zoom lens, 4 elements, 39.33 to 67.55 mm, f/4.7 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (14.746, 7.88),
    2: (7.768, 22.36),
    3: (2.437, 41.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-11.9397, -5.7371e-05, -6.9074e-08, 2.1695e-10, -1.1934e-11),
    5: (-3.9999, 4.8459e-05, 1.1679e-06, -3.3553e-08, 1.8999e-10),
    6: (0.0, 4.5164e-06, 4.8259e-07, -1.5885e-08, 2.4674e-11),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-423.1334, 7.5, 1.62004),  # 1
        (22.7144, 10.5774, 1.60311),
        (-18.0066, 1.0, None),
        (INF, d4, None),
        (-93.9148, 2.7, 1.53172),  # 5
        (-75.7413, 7.5731, None),
        (-10.5521, 1.5, 1.51633),
        (-26.3547, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805352A/example-2")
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
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
