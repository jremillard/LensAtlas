"""Camera lens, 5 elements, 34.99 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d9
    1: (INF, 3.512, 22.724261),
    2: (310.02, 3.891, 27.106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.8652e-05, -2.1199e-07, 4.6586e-10, -1.5993e-11),
    9: (0.0, 4.2343e-05, -7.5704e-07, 1.8309e-08, -7.132e-11),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (13.6671, 5.824, 1.7433),  # 1
        (67.7778, 1.001, 1.64769),
        (9.7893, d3, None),
        (INF, 1.8, None),
        (23.6675, 3.931, 1.788),  # 5
        (-10.7243, 0.9, 1.56732),
        (19.3964, 0.941, None),
        (72.2365, 1.495, 1.56384),
        (-219.9894, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5636067A/example-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
