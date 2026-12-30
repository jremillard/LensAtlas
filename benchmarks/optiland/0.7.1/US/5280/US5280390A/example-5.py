"""Zoom lens, 9 elements, 25.89 to 48.7 mm, f/3.9 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (9.055, 8.636574),
    2: (1.966, 37.095003),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.1941806e-05, 1.0516664e-07, -3.0873586e-09),
    11: (0.0, 5.1933004e-05, 8.5697682e-07, -9.3661558e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (267.611, 1.4, 1.834),  # 1
        (11.866, 3.593, None),
        (-110.0, 1.7, 1.49176),
        (-71.552, 0.15, None),
        (15.058, 3.155, 1.71736),  # 5
        (122.688, 5.263, None),
        (22.977, 3.703, 1.48749),
        (-9.368, 1.37, 1.84666),
        (-15.225, 2.055, None),
        (-28.531, 1.4, 1.58913),  # 10
        (-19.623, d11, None),
        (-19.123, 2.495, 1.80518),
        (-13.406, 2.978, None),
        (-12.383, 1.35, 1.834),
        (-17.214, 1.757, None),  # 15
        (-12.197, 1.4, 1.834),
        (-44.061, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5280390A/example-5")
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
print(json.dumps(out))
