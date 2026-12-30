"""Zoom lens, 7 elements, 28 to 70 mm, f/4.3 to 10.75. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (9.6388, 8.1479),
    2: (2.1909, 47.4168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.19797604, -3.180115265419e-05, 4.918745693776e-07, -5.888868149705e-09, 3.780920882816e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.48069, 1.45, 1.71714),  # 1
        (17.59279, 1.0651, None),
        (-15.9342, 2.6327, 1.835),
        (8.18269, 0.0721, None),
        (8.34719, 3.2, 1.497),  # 5
        (-13.71535, 1.9, None),
        (24.48134, 3.2, 1.56707),
        (-13.04924, 0.8, None),
        (INF, d9, None),
        (-51.17139, 2.75, 1.71778),  # 10
        (-13.89045, 1.4899, None),
        (-12.86978, 0.8, 1.85),
        (-31.05753, 1.9636, None),
        (-12.13531, 0.8, 1.835),
        (-86.92491, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986821A/embodiment-4")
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
