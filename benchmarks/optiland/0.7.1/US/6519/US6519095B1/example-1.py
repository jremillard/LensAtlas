"""Zoom lens, 8 elements, 39.301 to 151.77 mm, f/4.64 to 12.87. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16
    1: (1.819, 9.771, 7.121107),
    2: (6.834, 4.758, 23.970069),
    3: (10.79, 0.8, 63.862687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00015378, 1.2608e-06, -5.904e-09, 1.894e-09),
    13: (0.0, 4.2192e-05, 6.9873e-07, -6.6353e-09, -7.5044e-11),
    15: (0.0, 3.7256e-05, 1.0835e-06, -3.4821e-08, 4.334e-10),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (12.45, 3.75, 1.497),  # 1
        (-33.319, 0.1, None),
        (-36.125, 1.15, 1.7725),
        (60.478, d4, None),
        (-85.802, 1.0, 1.8061),  # 5
        (28.677, 1.5, 1.68893),
        (-558.45, 1.0, None),
        (INF, 3.0, None),
        (-131.755, 2.07, 1.48749),
        (-10.916, d10, None),  # 10
        (-13.805, 1.0, 1.788),
        (-45.382, 0.5, None),
        (-34.305, 2.78, 1.78472),
        (-16.161, 1.68, None),
        (-10.515, 1.12, 1.7725),  # 15
        (-38.2, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519095B1/example-1")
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
