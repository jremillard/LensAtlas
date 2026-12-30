"""Projection lens, 9 elements, 20.09 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (18.273463, 5.92629e-06, -4.31832e-09, 2.5794e-12, -3.65463e-16),
    2: (3.707776, 5.94675e-06, -7.12662e-09, 6.23619e-12, -1.97372e-15),
    17: (-30.0, 4.11329e-06, -1.68705e-08, -3.32521e-12, 1.17636e-14),
    18: (30.0, 5.29834e-06, -8.01132e-09, -7.85035e-12, 1.46477e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (167.2181, 7.0, 1.49091),  # 1
    (141.49277, 0.3, None),
    (81.21689, 2.0, 1.6968),
    (33.36225, 6.08, None),
    (61.73065, 2.0, 1.61293),  # 5
    (48.27901, 2.41, None),
    (75.78143, 2.0, 1.63854),
    (35.19476, 55.0, None),
    (41.59238, 3.5, 1.69894),
    (-640.52751, 2.1, None),  # 10
    (INF, 26.19, None),
    (-29.72193, 2.11, 1.78472),
    (31.79942, 12.65, 1.6968),
    (-58.28475, 0.5, None),
    (49.22762, 15.0, 1.6485),  # 15
    (-68.02103, 0.3, None),
    (84.67134, 2.83, 1.49091),
    (516.66369, 6.0, None),
    (INF, 38.0, 1.5168),
    (INF, 9.14281, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973848A/embodiment-3")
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
