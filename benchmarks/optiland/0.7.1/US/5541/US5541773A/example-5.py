"""Zoom lens for a compact camera, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10
    1: (15.6489, 8.58),
    2: (7.7855, 27.65),
    3: (2.5505, 55.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.9715, -0.00020398, -1.0877e-06, -6.6569e-09, 1.4048e-10),
    2: (-0.5379, -0.00015556, -8.6412e-07, 3.7076e-09, 1.449e-10),
    9: (-0.841, -2.8298e-05, -1.9299e-07, 2.4336e-09, -1.2189e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (27.8618, 2.972, 1.49241),  # 1
        (21.5741, 3.0, None),
        (45.5607, 1.5, 1.8061),
        (17.2884, 4.805, 1.51633),
        (-14.1883, 1.0, None),  # 5
        (INF, d6, None),
        (-35.8786, 3.8, 1.58144),
        (-15.9844, 3.541, None),
        (-10.8629, 1.5, 1.617),
        (-2837.7511, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5541773A/example-5")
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
