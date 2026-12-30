"""Zoom lens for a compact camera, 6 elements, 39.3 to 87.3 mm, f/3.6 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12
    1: (16.569, 8.48),
    2: (9.2187, 25.98),
    3: (4.389, 51.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.5417, -0.00024124, -3.4102e-07, 8.8744e-09, 2.0211e-11),
    2: (-11.0283, -0.00021236, -2.9449e-09, 1.0644e-08, -2.2049e-11),
    11: (0.0, 3.8597e-05, 1.1052e-07, 3.9029e-10, 6.9659e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-601.6186, 1.697, 1.5254),  # 1
        (-305.8471, 5.763, None),
        (-154.9839, 2.814, 1.7495),
        (27.3482, 2.742, 1.51633),
        (-27.7756, 0.7, None),  # 5
        (INF, 1.0, None),
        (73.35, 2.15, 1.50378),
        (-26.5899, d8, None),
        (-79.0261, 3.364, 1.6398),
        (-21.4393, 3.965, None),  # 10
        (-13.2391, 1.506, 1.755),
        (136.4861, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5541773A/example-8")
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
