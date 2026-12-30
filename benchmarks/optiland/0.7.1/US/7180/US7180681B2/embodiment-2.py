"""Zoom lens, 11 elements, 5.21 to 49.6 mm, f/1.63 to 2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21
    1: (0.48, 18.501, 5.22, 4.0, 0.875428),
    2: (13.14, 5.841, 1.509, 7.713, 0.87568),
    3: (16.534, 2.446, 5.292, 3.93, 0.878312),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.568634, -5.20957e-05, -0.000148437, 2.91878e-06, -3.03768e-06, -1.70468e-06, 8.78426e-07, -1.54981e-07, 7.62028e-09),
    15: (1.06695, -0.000192857, 0.0001965, -5.76613e-05, 8.13967e-06, -5.80924e-06, 2.36637e-06, -4.24741e-07, 2.67942e-08),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (36.9777, 1.1, 1.80518),  # 1
        (21.2506, 5.69, 1.497),
        (-110.732, 0.1, None),
        (19.6409, 3.351, 1.58913),
        (79.9994, d5, None),  # 5
        (46.0587, 0.65, 1.8061),
        (7.3039, 2.878, None),
        (-9.2476, 0.65, 1.804),
        (9.9378, 2.275, 1.92286),
        (-103.441, d10, None),  # 10
        (14.074, 4.701, 1.62299),
        (-9.1744, 0.65, 1.8061),
        (-38.8724, d13, None),
        (13.8237, 3.282, 1.58913),
        (-22.4108, 0.469, None),  # 15
        (94.0208, 3.88, 1.6727),
        (6.9808, 0.2, None),
        (7.9905, 3.43, 1.48749),
        (-34.1037, d19, None),
        (INF, 4.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7180681B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
