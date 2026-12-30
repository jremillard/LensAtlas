"""Infrared lens, 4 elements, 4.445 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.36889, -0.0062078, -0.0672, 0.11158, -0.10965, 0.034886),
    3: (-2.4207, 0.085293, -0.16764, 0.80729, -1.4196, 1.2978),
    5: (46.622, -0.029603, -0.16155, 0.61796, -0.86181, 0.66529),
    6: (-50.705, -0.050669, -0.046051, 0.20741, -0.40841, 0.43669),
    7: (-7.2612, -0.22125, 0.12355, -0.40046, 0.41312, -0.34437),
    8: (4.0417, -0.078337, 0.075, -0.034062, 0.015471, -0.0028597),
    9: (-36.141, -0.22157, 0.13687, -0.036937, 0.0049224, -0.00026314),
    10: (-40.876, -0.098465, 0.033099, -0.0073378, 0.00081625, -3.2649e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (1.274, 0.78, 1.5364),
    (2.767, 0.264, None),
    (INF, 0.092, None),
    (29.428, 0.329, 1.6162),  # 5
    (70.818, 0.451, None),
    (-3.463, 0.435, 1.5364),
    (-3.246, 0.662, None),
    (-6.03, 0.671, 1.5364),
    (3.525, 0.529, None),  # 10
    (INF, 0.21, 1.51),
    (INF, 0.077, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10228542B2/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
