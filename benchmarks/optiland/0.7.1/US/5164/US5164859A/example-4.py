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
    1: (13.03, 8.55),
    2: (3.68, 52.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 5.1790684e-05, 4.7086556e-09, 1.2883048e-08),
    11: (0.0, 7.8338341e-05, 2.6399271e-07, -1.7053536e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (142.505, 1.2, 1.73077),  # 1
        (23.815, 3.71, None),
        (-17.502, 1.1, 1.83481),
        (-88.112, 0.5, None),
        (36.799, 5.71, 1.68893),  # 5
        (-53.58, 0.7, None),
        (16.957, 4.58, 1.48749),
        (-11.382, 1.3, 1.80518),
        (-17.174, 0.1, None),
        (-126.722, 1.5, 1.49186),  # 10
        (-36.28, d11, None),
        (-27.954, 2.71, 1.80518),
        (-16.018, 3.16, None),
        (-13.373, 1.35, 1.834),
        (-22.778, 1.5, None),  # 15
        (-14.705, 1.4, 1.834),
        (-65.466, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5164859A/example-4")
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
