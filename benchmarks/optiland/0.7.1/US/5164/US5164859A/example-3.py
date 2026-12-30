"""Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (12.84, 8.55),
    2: (3.44, 52.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 4.2225508e-05, 1.7295002e-08, 8.5028257e-09),
    11: (0.0, 5.5112514e-05, 1.736811e-07, -2.0407004e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (175.046, 1.2, 1.73077),  # 1
        (25.922, 4.04, None),
        (-17.007, 1.1, 1.83481),
        (-92.259, 0.5, None),
        (27.14, 5.68, 1.68893),  # 5
        (-67.744, 0.77, None),
        (17.744, 4.42, 1.49782),
        (-11.279, 1.2, 1.84666),
        (-17.769, 0.1, None),
        (-125.499, 1.5, 1.73077),  # 10
        (-43.767, d11, None),
        (-31.042, 2.82, 1.80518),
        (-16.145, 2.89, None),
        (-13.421, 1.35, 1.834),
        (-24.923, 1.5, None),  # 15
        (-14.966, 1.4, 1.834),
        (-68.017, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5164859A/example-3")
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
print(json.dumps(out))
