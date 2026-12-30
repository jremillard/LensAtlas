"""Zoom lens for a compact camera, 6 elements, 39.3 to 87.3 mm, f/3.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (15.6352, 8.11),
    2: (8.153, 26.3),
    3: (3.2397, 52.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.5417, -0.00024341, 8.2272e-08, 6.586e-09, 9.8647e-12),
    2: (-11.0283, -0.00020934, 6.6351e-07, 1.0169e-09, 3.9174e-11),
    11: (0.0, 2.6712e-05, 3.3523e-08, 1.1775e-09, 6.3124e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-577.2554, 1.661, 1.5254),  # 1
        (-299.4361, 5.063, None),
        (-62.6196, 1.68, 1.7495),
        (45.3765, 3.265, 1.51633),
        (-24.3885, 0.65, None),  # 5
        (78.4443, 3.07, 1.50378),
        (-25.3373, 1.149, None),
        (INF, d8, None),
        (-38.3705, 4.024, 1.60342),
        (-18.3614, 4.474, None),  # 10
        (-12.8237, 1.506, 1.741),
        (-393.7515, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5541773A/example-10")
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
