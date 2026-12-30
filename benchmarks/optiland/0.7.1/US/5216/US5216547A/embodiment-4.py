"""Zoom lens, 6 elements, 36.22 to 67.55 mm, f/4.7 to 7.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d13
    1: (4.0, 13.926, 8.89),
    2: (7.509, 8.705, 19.48),
    3: (10.09, 4.476, 33.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 6.7467e-05, -6.8792e-07, 4.2566e-08),
    12: (0.0, 4.5117e-05, -1.509e-08, 5.0234e-10),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (12.753, 1.2, 1.80518),  # 1
        (10.026, 0.5, None),
        (9.97, 3.95, 1.48749),
        (30.359, d4, None),
        (INF, 2.1, None),  # 5
        (-9.144, 1.0, 1.7725),
        (-14.257, 0.2, None),
        (-16.664, 2.3, 1.6223),
        (-12.001, 0.2, None),
        (-496.546, 2.25, 1.51633),  # 10
        (-15.11, d11, None),
        (-16.508, 2.0, 1.6516),
        (-464.654, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5216547A/embodiment-4")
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
