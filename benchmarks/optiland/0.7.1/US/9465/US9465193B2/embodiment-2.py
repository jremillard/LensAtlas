"""Miniature camera lens, 5 elements, 3.387 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.10738, -0.019082, -0.00099981, -0.058806, 0.010379, -0.065891, 0.0),
    2: (-93.209, 0.012445, -0.021501, -0.040995, -0.33752, 0.45009, 0.0),
    4: (92.829, 0.025553, 0.18011, -0.50392, 0.6103, -0.18093, 0.0),
    5: (-6.9459, 0.11646, 0.25639, -0.48488, 0.64623, 0.012825, 0.0),
    6: (-1239.1, -0.00058983, -0.095556, 0.20519, -0.21892, -0.098663, 0.0),
    8: (-145.07, -0.068535, 0.038451, -0.23296, 0.071944, 0.1623, -0.20121),
    9: (15.765, -0.024612, 0.0037582, -0.031717, 0.031079, -0.019065, 0.0047655),
    10: (-15.766, -0.24584, 0.072945, 0.014393, -0.0079326, 0.00029259, 0.0001354),
    11: (-7.0197, -0.14341, 0.057976, -0.021742, 0.0040914, -0.00028237, 7.9249e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2801, 0.6414, 1.53556),  # 1
    (-5.1048, 0.0, None),
    (INF, 0.04, None),
    (12.5776, 0.3, 1.64),
    (1.6842, 0.2284, None),  # 5
    (11.0073, 0.355, 1.53556),
    (INF, 0.3235, None),
    (-3.2415, 0.4676, 1.64),
    (-5.6321, 0.055, None),
    (1.4826, 0.5585, 1.53556),  # 10
    (1.2108, 0.1592, None),
    (INF, 0.3, 1.62),
    (INF, 0.44, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465193B2/embodiment-2")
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
