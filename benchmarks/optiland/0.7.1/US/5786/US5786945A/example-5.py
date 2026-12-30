"""Zoom lens, 5 elements, 39.41 to 67.48 mm, f/6.43 to 11.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.338, 9.063696),
    2: (6.028, 21.224206),
    3: (2.7, 37.300967),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 8.747e-05, 2.1386e-07, 3.8566e-09, 6.9078e-12),
    8: (0.0, 6.9406e-05, 2.7756e-07, 6.7331e-09, -4.3529e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-30.8268, 1.0, 1.58423),  # 1
        (151.3777, 0.2, None),
        (32.3126, 5.8362, 1.49241),
        (-29.3156, 0.6, None),
        (-99.622, 6.6201, 1.48749),  # 5
        (-15.4004, 1.0, None),
        (INF, d7, None),
        (-119.0289, 2.0, 1.49241),
        (-182.8, 7.4878, None),
        (-9.2019, 3.1369, 1.49241),  # 10
        (-29.7695, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786945A/example-5")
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
