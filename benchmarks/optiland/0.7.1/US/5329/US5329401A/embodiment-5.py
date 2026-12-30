"""Zoom lens, 14 elements, 18.4 to 27.3 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d15, d24
    1: (9.147, 6.616, 8.058, 50.195679),
    2: (2.641, 10.597, 4.076, 57.570693),
    3: (0.502, 12.842, 1.832, 61.725764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.5694e-05, -1.1607e-08, 1.8735e-11, 2.8146e-14),
}  # fmt: skip


def rows(d7, d12, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (48.498, 1.8, 1.86994),  # 1
        (15.829, 11.0, None),
        (-48.419, 1.5, 1.84042),
        (479.543, 13.69, None),
        (42.228, 4.3, 1.69911),  # 5
        (-30.868, 1.3, 1.90265),
        (218.115, d7, None),
        (44.084, 1.5, 1.80384),
        (18.238, 4.0, 1.4645),
        (-110.754, 0.1, None),  # 10
        (36.956, 4.0, 1.51454),
        (-48.126, d12, None),
        (-36.432, 3.0, 1.7847),
        (-16.787, 1.5, 1.7481),
        (164.469, d15, None),  # 15
        (21.601, 2.5, 1.51835),
        (37.689, 1.0, None),
        (23.788, 2.0, 1.80458),
        (19.149, 3.7, None),
        (-285.297, 4.0, 1.51454),  # 20
        (-23.565, 0.2, None),
        (115.249, 7.0, 1.49782),
        (-16.557, 1.5, 1.80458),
        (-43.42, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329401A/embodiment-5")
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
