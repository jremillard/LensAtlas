"""Zoom lens, 9 elements, 30.8 to 78.504 mm, f/4.1 to 10.4. Optiland 0.7.1.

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
    1: (12.1245, 3.744334),
    2: (5.4136, 21.818377),
    3: (1.5051, 48.666152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -1.638e-06, 7.088e-08, -3.773e-10, 4.873e-13),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (25.145, 2.0, 1.59507),  # 1
        (40.876, 2.7, None),
        (-22.461, 6.5, 1.84042),
        (64.158, 0.2, None),
        (17.452, 2.0, 1.79631),  # 5
        (9.525, 6.8, 1.53996),
        (-23.454, 0.2, None),
        (22.073, 2.0, 1.5186),
        (-284.716, 2.64, None),
        (INF, 1.2, 1.53172),  # 10
        (-69.655, d11, None),
        (-22.439, 3.3, 1.79668),
        (-13.502, 2.5, None),
        (-11.699, 1.2, 1.78797),
        (-34.604, 3.1, None),  # 15
        (-15.949, 1.3, 1.62041),
        (-50.276, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-7")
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
