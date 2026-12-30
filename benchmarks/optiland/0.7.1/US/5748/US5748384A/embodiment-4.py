"""Zoom lens, 8 elements, 29 to 68 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d17
    1: (32.72, 0.99, 11.97, 36.94),
    2: (10.31, 6.32, 6.65, 49.56),
    3: (1.2, 11.44, 1.52, 61.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.20532e-05, 3.71259e-08, -1.13988e-10, 5.6041e-13),
    6: (0.0, -7.76686e-06, -7.61442e-09, -6.03861e-11, 1.17792e-13),
}  # fmt: skip


def rows(d5, d9, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (159.017, 1.3, 1.62041),  # 1
        (18.276, 6.05, None),
        (40.354, 0.2, 1.52249),
        (29.25, 3.59, 1.7552),
        (50.73, d5, None),  # 5
        (25.326, 0.1, 1.52249),
        (25.326, 5.58, 1.72916),
        (-37.891, 1.1, 1.84666),
        (-258.549, d9, None),
        (INF, 4.24, None),  # 10
        (-148.524, 3.5, 1.76182),
        (-20.119, 1.1, 1.66446),
        (56.878, d13, None),
        (137.802, 3.59, 1.6968),
        (-29.004, 1.73, None),  # 15
        (-17.464, 1.1, 1.84666),
        (-25.628, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5748384A/embodiment-4")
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
