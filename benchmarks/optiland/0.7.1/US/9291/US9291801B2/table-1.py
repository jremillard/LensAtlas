"""Wide-angle lens, 5 elements, 2.87 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.006713, 0.000151),
    2: (0.0, 0.01667, 0.0004431),
    3: (0.0, 0.03703, -0.003694),
    4: (0.0, 0.01016, -0.008772),
    5: (0.0, -0.006026, 0.000557),
    6: (0.0, 0.008672, -0.0008222),
    8: (0.0, 0.01542, -0.003746),
    9: (0.0, 0.03297, -0.004211),
    10: (0.0, 0.06873, 0.007125),
    11: (0.0, 0.03874, 0.01252),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.927, 0.6, 1.535),  # 1
    (-372.607, 0.496, None),
    (96.016, 0.6, 1.535),
    (1.854, 1.979, None),
    (-6.174, 1.293, 1.535),  # 5
    (-2.498, 0.84, None),
    (INF, 0.346, None),
    (2.512, 1.442, 1.535),
    (-1.879, 0.1, None),
    (-1.553, 0.348, 1.614),  # 10
    (-5.309, 0.7, None),
    (INF, 0.7, 1.517),
    (INF, 1.523, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291801B2/table-1")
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
