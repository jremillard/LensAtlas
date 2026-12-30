"""Infrared lens, 4 elements, 2.853 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-6.5773, 0.15843, -0.17707, 0.11092, -0.21334, 0.22615, -0.27894),
    4: (-112.42, -0.043452, -0.1552, 0.12185, -0.49657, 0.59533, -0.25551),
    5: (1.7359, -0.058098, -0.72591, 0.98246, -0.25189, 0.93169, -0.91004),
    6: (-0.38612, 0.62426, -1.8306, 2.1229, -1.3213, 0.91464, -0.35629),
    7: (-12.6, 0.65756, -1.5397, 1.8805, -1.968, 1.4189, -0.44245),
    8: (-18.991, -0.18488, 0.30786, -0.32318, 0.077491, 0.053237, -0.023297),
    9: (-0.98415, -0.36354, 0.18958, -0.10438, 0.041272, -0.008517, 0.000674),
    10: (-0.83364, -0.32663, 0.1242, -0.042199, 0.008644, -0.000839, 1.3e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.121, None),  # 1
    (INF, -0.121, None),
    (1.658, 0.474, 1.6235),
    (7.506, 0.533, None),
    (-2.004, 0.3, 1.6235),  # 5
    (-1.974, 0.181, None),
    (-1.201, 0.539, 1.6235),
    (-1.717, 0.122, None),
    (0.956, 0.55, 1.6235),
    (0.987, 0.696, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.365, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10209495B2/embodiment-3")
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
