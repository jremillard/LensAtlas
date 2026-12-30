"""Zoom lens, 5 elements, 35 to 70 mm, f/4.6 to 6.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (26.615, 43.30641),
    2: (12.905, 53.300091),
    3: (3.214, 67.428124),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0194, 1.2526e-06, 1.9987e-09, 6.5313e-12, 0.0),
    6: (-0.0603, 4.0635e-06, 2.0012e-09, 5.0181e-10, 1.6818e-12),
    9: (0.6594, -8.5593e-05, 9.025e-08, -2.3955e-08, 2.5014e-10),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (83.307, 1.8, 1.72),  # 1
        (17.098, 6.36, None),
        (20.275, 3.0, 1.78472),
        (27.269, d4, None),
        (INF, 1.0, None),  # 5
        (15.141, 7.77, 1.58913),
        (-16.645, 1.5, 1.5927),
        (150.176, 4.66, None),
        (-196.371, 1.8, 1.6779),
        (101.135, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-1")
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
