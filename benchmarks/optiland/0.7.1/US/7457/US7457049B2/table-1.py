"""Zoom lens, 17 elements, 18.609 to 193.925 mm, f/3.61 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d22, d30, d32
    1: (2.76, 30.74, 6.475, 34.404, 2.12398),
    2: (30.833, 12.199, 2.695, 60.818, 2.12377),
    3: (59.564, 1.001, 1.741, 75.6, 2.13674),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 2.28361e-05, -4.47122e-08, 9.9225e-11, 7.1614e-14),
    16: (-1.0, 1.10863e-05, -7.06322e-09, 5.21498e-10, 0.0),
    23: (-1.0, -4.96143e-05, 3.47894e-08, -3.06711e-11, -1.15546e-12),
}  # fmt: skip


def rows(d5, d14, d22, d30, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (119.139, 1.3, 1.84666),  # 1
        (69.935, 6.75, 1.497),
        (-6256.068, 0.1, None),
        (65.908, 5.18, 1.72916),
        (212.268, d5, None),  # 5
        (923.887, 0.03, 1.5361),
        (125.002, 1.0, 1.835),
        (15.334, 6.39, None),
        (-32.817, 1.0, 1.8042),
        (51.486, 0.1, None),  # 10
        (36.593, 4.7, 1.84666),
        (-36.593, 2.24, None),
        (-18.995, 1.0, 1.7725),
        (-32.495, d14, None),
        (INF, 0.6, None),  # 15
        (34.6, 0.15, 1.5361),
        (36.544, 3.16, 1.497),
        (-655.923, 0.1, None),
        (21.362, 5.02, 1.48749),
        (-44.594, 0.67, None),  # 20
        (-27.873, 1.0, 1.834),
        (258.467, d22, None),
        (56.957, 0.14, 1.5361),
        (150.404, 3.54, 1.54072),
        (-31.968, 0.1, None),  # 25
        (90.189, 3.46, 1.51742),
        (-40.231, 0.1, None),
        (71.52, 1.0, 1.834),
        (15.133, 3.15, 1.5168),
        (23.842, d30, None),  # 30
        (4.0, 1.5168, None),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7457049B2/table-1")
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
