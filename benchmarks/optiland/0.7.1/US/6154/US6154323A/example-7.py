"""Compact zoom with a diffractive surface, 39.33 to 101.32 mm, example 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (12.6624, 8.8),
    2: (6.52561, 30.02),
    3: (2.7, 64.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (70.7311, -2.29425e-05, 3.74612e-07, -7.53021e-10, -8.85595e-11),
    2: (363.26, 8.89825e-05, 1.03603e-06, 5.369e-09, -1.11943e-10),
    7: (-109.913, 6.23e-05, 9.88073e-07, -8.80801e-09, 2.60162e-10),
    8: (-61.0569, 6.53091e-05, -1.41518e-06, 6.91849e-09, 9.95723e-11),
    9: (0.0, 8.58424e-09, 2.22881e-10, -9.27162e-12, 1.01544e-13),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (80.12904, 2.0, 1.49241),  # 1
        (148.52362, 1.75794, None),
        (-189.38481, 2.05117, 1.60562),
        (9.92073, 10.5814, 1.56384),
        (-13.73034, 1.0, None),  # 5
        (INF, d6, None),
        (-49.84574, 2.0, 1.49241),
        (-75.83966, 6.23613, None),
        (-8.53218, 0.0, 1001.0),
        (-8.53224, 1.5, 1.51633),  # 10
        (-22.87514, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154323A/example-7")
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
