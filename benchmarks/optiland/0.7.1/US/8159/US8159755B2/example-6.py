"""Zoom lens, 7 elements, 6 to 24 mm, f/3.67 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.3  # no value depends on it

POSITIONS = {  # d3, d10, d12
    1: (19.41, 2.97, 4.65),
    2: (6.08, 5.45, 10.52),
    3: (0.4, 5.64, 20.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00012913, 1.65454e-05, -2.88882e-07, 1.63836e-09),
    2: (-2.394, 0.00010367, -2.06447e-05, 1.96386e-06, -3.52837e-08),
    3: (0.0, -0.000210704, 1.59927e-05, 1.31718e-07, -7.70252e-09),
    5: (-1.712, 0.00157142, -1.95305e-05, 5.49869e-06, -3.82174e-07),
    8: (6.225, 0.00333117, -7.5299e-05, 7.63477e-05, -7.48006e-06),
    11: (0.0, 0.000153327, -7.00482e-06, 9.89857e-07, -4.16068e-08),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-22.25, 0.7, 1.883),  # 1
        (9.755, 1.8, 1.94595),
        (20.342, d3, None),
        (INF, -0.4, None),
        (5.106, 2.12, 1.8061),  # 5
        (13.632, 1.11, 1.84666),
        (4.258, 2.49, 1.58313),
        (9.232, 0.64, None),
        (INF, 0.1, None),
        (INF, d10, None),  # 10
        (-42.465, 1.8, 1.497),
        (-6.455, d12, None),
        (-12.262, 0.6, 1.497),
        (INF, 0.1, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8159755B2/example-6")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
print(json.dumps(out))
