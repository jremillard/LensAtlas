"""Zoom lens, 9 elements, 25.9 to 48.7 mm, f/3.9 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (8.441, 8.761859),
    2: (1.966, 36.282042),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 9.2759807e-05, 7.2599846e-07, -5.2886433e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-5000.0, 1.4, 1.7725),  # 1
        (11.061, 2.493, None),
        (36.851, 4.274, 1.53172),
        (860.513, 0.2, None),
        (16.692, 2.72, 1.70154),  # 5
        (80.849, 4.749, None),
        (22.976, 3.575, 1.48749),
        (-10.328, 1.37, 1.84666),
        (-15.343, 2.137, None),
        (-22.859, 1.4, 1.49176),  # 10
        (-16.333, d11, None),
        (-19.724, 2.47, 1.80518),
        (-13.453, 3.027, None),
        (-12.053, 1.35, 1.834),
        (-20.523, 1.737, None),  # 15
        (-13.445, 1.4, 1.834),
        (-44.567, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5280390A/example-9")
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
