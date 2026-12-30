"""Zoom lens, 10 elements, 35.99 to 87.23 mm, f/3.69 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (8.76, 8.65, 12.9),
    2: (4.36, 5.26, 27.83),
    3: (0.6, 3.2, 49.18),
}

ASPHERES = {  # surface: K, A4, A6
    10: (3.24822, 3.64966e-05, 2.19988e-07),
    14: (8.74955, 7.09209e-05, 4.32173e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-49.649, 1.0, 1.7725),  # 1
        (164.447, 0.2, None),
        (29.342, 1.0, 1.8061),
        (15.55, 1.73, None),
        (18.512, 5.0, 1.71736),  # 5
        (42.005, d6, None),
        (26.65, 3.5, 1.6968),
        (826.088, 0.3, None),
        (27.985, 1.5, 1.492),
        (41.512, 1.0, None),  # 10
        (75.464, 1.97, 1.72825),
        (15.039, 6.69, 1.51633),
        (-20.141, d13, None),
        (-40.127, 1.5, 1.492),
        (-54.365, 1.0, None),  # 15
        (-308.138, 5.5, 1.76182),
        (-31.543, 3.4, None),
        (-11.965, 1.2, 1.7725),
        (-272.722, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-4")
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
