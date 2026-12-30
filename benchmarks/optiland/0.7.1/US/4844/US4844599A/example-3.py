"""Zoom lens, 9 elements, 36.2 to 68 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (41.0, 1.5, 38.56801),
    2: (18.0, 9.18, 38.562198),
    3: (2.03, 19.2, 38.550323),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 2.2413e-07, -3.214e-09, 7.5129e-13),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (61.738, 1.85, 1.79952),  # 1
        (24.613, 9.53, None),
        (-400.662, 1.75, 1.7725),
        (147.834, 0.1, None),
        (39.374, 4.48, 1.80518),  # 5
        (84.698, 0.2, 1.58921),
        (84.698, d7, None),
        (51.342, 4.61, 1.7725),
        (-206.967, 2.7, None),
        (27.516, 6.03, 1.7725),  # 10
        (-359.81, 0.77, None),
        (-101.819, 7.0, 1.80518),
        (19.739, 6.22, None),
        (-914.731, 3.28, 1.62588),
        (-34.321, d15, None),  # 15
        (-35.0, 1.7, 1.58913),
        (-39.055, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4844599A/example-3")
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
