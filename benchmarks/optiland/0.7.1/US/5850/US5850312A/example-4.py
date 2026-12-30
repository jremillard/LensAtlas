"""Zoom lens, 5 elements, 36 to 76.5 mm, f/4.63 to 8.26. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d10
    1: (4.83, 13.31, 10.478771),
    2: (5.55, 5.45, 31.730511),
    3: (3.44, 1.58, 53.926324),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.3489e-05, 6.4043e-08, 1.9443e-09, 0.0),
    3: (-1.678, -0.00017571, -1.3611e-06, -3.6953e-08, 4.5263e-10),
    8: (-15.4239, -7.8313e-05, 1.3324e-07, -1.4315e-09, 6.7894e-12),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (67.684, 2.0, 1.49241),  # 1
        (61.627, d2, None),
        (-34.829, 8.15, 1.56883),
        (-7.293, 2.38, 1.76182),
        (-10.595, 1.0, None),  # 5
        (INF, d6, None),
        (-164.318, 2.32, 1.59551),
        (-34.286, 5.58, None),
        (-13.433, 1.8, 1.6935),
        (44509.3797, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5850312A/example-4")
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
