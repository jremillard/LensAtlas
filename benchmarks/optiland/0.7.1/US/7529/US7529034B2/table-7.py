"""Zoom projection lens, 14 elements, 15.91 to 30.78 mm, f/2.29 to 3.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d13, d24, d28
    1: (6.41, 24.73, 34.0, 0.4004116),
    2: (4.44, 11.15, 43.79, 0.3172463),
    3: (3.35, 0.79, 57.77, 0.1286258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.11826, 4.26516e-05, -9.49208e-08, 1.42583e-09, -9.15188e-12, 3.1822e-14),
    19: (10.047, 2.01054e-05, 3.68014e-09, 2.088e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d13, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (60.459, 2.0, 1.8061),  # 1
        (14.751, 5.85, None),
        (-23.9, 1.4, 1.84666),
        (34.61, 5.44, 1.72825),
        (-17.855, 0.88, None),  # 5
        (-15.437, 1.46, 1.8042),
        (-44.323, 0.2, None),
        (INF, 2.6, 1.84666),
        (-37.03, d9, None),
        (-15.711, 1.4, 1.8042),  # 10
        (-23.734, 0.2, None),
        (INF, 2.03, 1.72342),
        (-64.695, d13, None),
        (32.763, 4.95, 1.497),
        (-67.053, 0.2, None),  # 15
        (69.008, 2.5, 1.48749),
        (-563.104, 8.51, None),
        (-27.396, 4.2, 1.8061),
        (-61.583, 5.15, None),
        (-348.537, 3.71, 1.5168),  # 20
        (-26.991, 0.2, None),
        (123.928, 1.4, 1.834),
        (20.896, 6.89, 1.4565),
        (-36.431, d24, None),
        (-100.0, 3.0, 1.7725),  # 25
        (-44.0, 0.66, None),
        (INF, 3.0, 1.48745),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529034B2/table-7")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
