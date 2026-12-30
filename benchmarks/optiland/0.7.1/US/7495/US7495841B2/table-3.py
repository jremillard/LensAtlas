"""Zoom projection lens, 12 elements, 15.94 to 30.72 mm, f/2.29 to 3.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d9, d11, d22, d24
    1: (0.94, 1.64, 24.0, 34.0, 0.5056774),
    2: (5.65, 1.29, 11.1, 42.54, 0.4850705),
    3: (3.16, 1.1, 0.79, 55.55, 0.4393288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.457751, 3.33516e-05, -9.87538e-08, 8.90413e-10, -4.42113e-12, 1.15077e-14),
    17: (1.427, 3.49513e-05, 3.79813e-08, -1.21165e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d11, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (210.932, 2.2, 1.48749),  # 1
        (-217.678, d2, None),
        (88.368, 2.0, 1.8061),
        (14.052, 7.6, None),
        (-25.318, 2.69, 1.62299),  # 5
        (323.119, 2.68, 1.80518),
        (-32.527, 2.04, None),
        (-13.683, 1.4, 1.8042),
        (-27.209, d9, None),
        (946.502, 3.02, 1.53172),  # 10
        (-28.286, d11, None),
        (22.112, 5.58, 1.497),
        (-60.925, 5.19, None),
        (330.275, 1.6, 1.497),
        (-593.952, 1.87, None),  # 15
        (-23.262, 1.6, 1.80139),
        (-64.985, 4.04, None),
        (1177.916, 4.55, 1.51823),
        (-20.427, 0.2, None),
        (903.872, 1.4, 1.801),  # 20
        (21.729, 6.23, 1.48749),
        (-36.939, d22, None),
        (INF, 3.0, 1.48745),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7495841B2/table-3")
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
