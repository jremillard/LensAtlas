"""Zoom lens, 7 elements, 39.332 to 73.335 mm, f/3.997 to 7.452. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (12.924, 7.447),
    2: (6.717, 22.446),
    3: (2.894, 39.668),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.8529e-05, 7.2277e-09, -8.1442e-10),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.9351, 2.996, 1.56384),  # 1
        (102.4003, 1.4236, None),
        (-21.1329, 3.0186, 1.834),
        (38.1165, 1.1754, None),
        (-496.213, 4.0961, 1.48749),  # 5
        (-16.1071, 0.7166, None),
        (35.9373, 2.699, 1.58267),
        (-37.5401, 1.8706, None),
        (INF, d9, None),
        (-72.2003, 2.9984, 1.5005),  # 10
        (-24.404, 0.1945, None),
        (-64.1976, 1.2972, 1.5005),
        (109.3869, 6.0675, None),
        (-12.8938, 1.5986, 1.7725),
        (-35.006, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5109299A/embodiment-2")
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
