"""Miniature camera lens, 4 elements, 2.56 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.7354, -0.024003, -0.0075346, -0.0067209, 0.0060803, -0.021473, 0.012364, -0.0017349),
    2: (-6.3459, -0.040073, -0.023053, -0.027752, 0.016195, 0.0033039, -0.0027646, 0.0011259),
    4: (0.5587, -0.11578, -0.0050949, -0.19019, 0.1517, -0.077018, 0.014587, 0.022859),
    5: (3.4656, 0.01348, -0.13969, -0.094474, 0.18379, -0.24467, 0.10573, 0.0069279),
    6: (0.0, 0.036031, -0.16504, 0.22961, -0.15991, 0.085202, -0.079465, 0.015351),
    7: (-0.537, -0.22493, 0.66619, -1.2917, 1.586, -1.011, 0.30611, -0.034677),
    8: (-15.983, -0.63749, 0.55138, -0.47617, 0.41691, -0.21333, 0.053312, -0.0051217),
    9: (-5.1778, -0.37089, 0.34114, -0.22096, 0.088733, -0.019355, 0.0015132, 5.872e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5969, 0.5336, 1.62),  # 1
    (2.3046, 0.1621, None),
    (INF, 0.2317, None),
    (1.5219, 0.3797, 1.53),
    (2.3004, 0.4121, None),  # 5
    (17.3641, 0.4832, 1.53),
    (-2.3038, 0.2762, None),
    (1.2824, 0.26, 1.53),
    (0.8774, 0.2014, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.4499, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11137571B2/embodiment-3")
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
