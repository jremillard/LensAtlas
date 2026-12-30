"""Zoom lens, 7 elements, 4.52278 to 13.03552 mm, f/2.5133 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (13.53208, 2.14294, 0.84554, 1.2005),
    2: (7.42223, 6.24423, 0.45979, 1.2005),
    3: (2.0, 14.00455, 0.24109, 1.2005),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00031603, -3.9521e-06, 6.0589e-08),
    8: (0.0, -0.00051306, 1.848e-08, -4.073e-06),
    12: (0.0, 0.0010356, 2.4472e-06, 4.4957e-09),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-35980.0, 0.8, 1.6935),  # 1
        (18.1592, 0.493, None),
        (22.4692, 0.8, 1.7432),
        (5.398, 1.5765, None),
        (7.2381, 1.72, 1.84666),  # 5
        (13.8584, d6, None),
        (INF, 1.0, None),
        (4.229112, 2.9761, 1.8061),
        (-12150.0, 0.5, 1.84666),
        (3.2233, 0.6831, None),  # 10
        (5.4229, 1.4251, 1.6935),
        (40.7916, d12, None),
        (25.5987, 1.9952, 1.8061),
        (-16.8356, d14, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6538824B1/example-4")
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
