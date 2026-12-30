"""Zoom lens, 9 elements, 5.1 to 14.65 mm, f/3.74 to 5.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (10.90199, 2.75644, 4.00009),
    2: (4.67628, 6.47321, 4.000252),
    3: (1.01321, 12.75508, 4.000721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5486, 0.00044029, 3.1891e-05, -9.0692e-07, 7.1345e-08),
    9: (-1.8519, 0.00033705, -4.9252e-06, 5.6338e-06, -6.2792e-07),
    15: (0.2569, 0.0012343, -8.9317e-05, 4.9433e-05, -5.6502e-06),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (11.0022, 0.8, 1.85135),  # 1
        (4.0283, 3.4, None),
        (-45.7285, 0.8, 1.618),
        (20.6681, 0.5, None),
        (9.926, 1.2, 1.84666),  # 5
        (22.9745, d6, None),
        (6.5277, 1.5, 1.49782),
        (-19.6947, 0.8, 1.8061),
        (-20.5648, 1.547, None),
        (INF, 0.5, None),  # 10
        (16.3915, 2.5792, 1.603),
        (-5.4283, 0.5892, 1.84666),
        (-9.9873, 0.6159, None),
        (2365.688, 0.3437, 1.6968),
        (8.5478, d15, None),  # 15
        (-37.3779, 0.63, 1.48749),
        (-31.0641, 1.0, None),
        (INF, 0.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369021B2/example-4")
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
