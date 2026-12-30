"""Zoom lens, 11 elements, 6.40231 to 62.70041 mm, f/2.816 to 3.5941. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d20
    1: (1.0, 23.39592, 5.09544, 3.97781, 4.88211),
    2: (13.05206, 11.34386, 0.97854, 5.27566, 7.70115),
    3: (22.196, 2.2, 0.8, 10.9099, 2.24542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9793, 3.6708e-05, 7.452e-08, -4.0705e-09, 0.0),
    19: (0.4553, -0.00019995, -1.7051e-06, 3.9508e-07, -1.0605e-08),
    20: (29.7493, -5.3623e-05, -5.1337e-06, 7.9397e-07, -1.7128e-08),
}  # fmt: skip


def rows(d6, d11, d12, d18, d20):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (47.2089, 1.8, 1.84666),  # 1
        (30.6191, 0.16, None),
        (31.5515, 6.15, 1.497),
        (-343.0695, 0.15, None),
        (25.6126, 4.25, 1.618),  # 5
        (94.3624, d6, None),
        (103.8659, 1.1, 1.883),
        (8.3426, 4.2, None),
        (-22.5897, 0.85, 1.51823),
        (10.5805, 3.55, 1.84666),  # 10
        (63.1204, d11, None),
        (INF, d12, None),
        (7.9669, 3.5, 1.618),
        (-9.6982, 0.8, 1.6935),
        (-26.4073, 0.2, None),  # 15
        (11.3436, 2.2, 1.497),
        (-40.9591, 0.8, 1.72047),
        (5.2191, d18, None),
        (9.9801, 2.9, 1.497),
        (-35.3067, d20, None),  # 20
        (INF, 1.2, 1.51633),
        (INF, 1.1, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829101B2/example-8")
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
