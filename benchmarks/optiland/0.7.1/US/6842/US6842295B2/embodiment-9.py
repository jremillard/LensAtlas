"""Miniature camera lens, 2 elements, 4.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.06047, 0.0, 0.0715253, 0.0, -0.00928424, 0.0, 0.00373723, 0.0, -0.000222709),
    2: (-1.267306, 0.0, -0.0956477, 0.0, 0.0780424, 0.0, 0.0145746, 0.0, -0.00555543),
    3: (-0.9248751, -0.119134, -0.06461, -0.009537, -0.00858963, -0.000154465, 0.00339927, -2.62721e-06, -0.000421151),
    4: (-0.086026, -0.176537, 0.0421846, -0.00047473, -0.021658, 1.25086e-05, 0.00444663, 4.24984e-06, -0.000337243),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.8735, 1.2083, 1.51081),  # 1
    (3.6085, 0.4602, None),
    (1.7947, 1.0, 1.51081),
    (1.905, 1.96112, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6842295B2/embodiment-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
