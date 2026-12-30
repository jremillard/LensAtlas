"""Zoom lens, 5 elements, 23.2 to 87.8 mm, f/5.65 to 10.75. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d11
    1: (1.3, 5.6, 8.997878),
    2: (4.8, 2.48, 25.375944),
    3: (7.23, 0.5, 59.635637),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00100105, -8.20597e-06, -8.87075e-07, 0.0, 0.0),
    9: (0.0, 0.000681194, 5.76885e-08, 1.21103e-06, -5.22516e-08, 2.55387e-09),
    10: (-0.5964, -8.8075e-08, -1.03748e-05, 7.21087e-07, -2.04853e-08, 1.63552e-10),
    11: (0.0, -0.00049266, 8.10285e-06, -9.08402e-08, 3.98813e-10, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-26.976, 1.16, 1.849316),  # 1
        (-155.784, 0.1, None),
        (9.539, 2.68, 1.48749),
        (87.292, d4, None),
        (INF, 0.3, None),  # 5
        (17.653, 1.0, 1.48749),
        (-501.503, 1.37, None),
        (-7.909, 4.0, 1.489733),
        (-5.099, d9, None),
        (-7.372, 1.0, 1.48862),  # 10
        (28.204, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185049B1/embodiment-3")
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
