"""Zoom lens, 7 elements, 36 to 68 mm, f/3.6 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (11.69, 9.71),
    2: (6.793, 23.61),
    3: (3.459, 41.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 2.4426859e-05, -5.9747061e-08, 5.811304e-09),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (20.184, 1.76, 1.73101),  # 1
        (23.029, 2.291, None),
        (-21.745, 6.246, 1.76182),
        (-31.355, 3.565, None),
        (35.245, 4.192, 1.589),  # 5
        (-10.236, 1.535, 1.80518),
        (-17.986, d7, None),
        (-41.66, 3.055, 1.80518),
        (-16.655, 2.059, None),
        (-14.658, 1.35, 1.834),  # 10
        (-41.379, 2.253, None),
        (-16.246, 1.4, 1.834),
        (-54.551, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906077A/example-3")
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
