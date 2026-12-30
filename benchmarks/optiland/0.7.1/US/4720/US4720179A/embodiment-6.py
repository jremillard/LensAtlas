"""Zoom lens, 8 elements, 39 to 97 mm, f/3.6 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (13.84, 10.080651),
    2: (7.99, 28.908375),
    3: (3.84, 62.051397),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.7199e-05, -6.4881e-08, 1.9095e-09, -9.6176e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (29.587, 1.77, 1.6968),  # 1
        (66.847, 1.89, None),
        (-20.327, 1.41, 1.83481),
        (-103.024, 0.32, None),
        (-49.0, 6.69, 1.72342),  # 5
        (-22.896, 2.99, None),
        (31.605, 4.25, 1.51454),
        (-11.453, 2.5, 1.80518),
        (-19.53, d9, None),
        (-60.655, 3.43, 1.80518),  # 10
        (-17.536, 1.37, None),
        (-15.251, 1.63, 1.834),
        (-34.886, 2.47, None),
        (-15.036, 1.63, 1.834),
        (-91.81, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4720179A/embodiment-6")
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
