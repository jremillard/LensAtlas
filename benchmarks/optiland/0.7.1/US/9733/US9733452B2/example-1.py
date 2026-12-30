"""Miniature camera lens, 3 elements, 1.261 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (1.3254, -1.2526, 13.739, -494.71, 7510.9, -63337.0, 212720.0),
    4: (0.8127, -0.61063, -10.199, 109.09, 344.41, -6989.9, 19473.0),
    5: (-2.0708, -1.0513, -18.279, 727.82, -4606.1, 3298.2, 32064.0),
    6: (-3.8028, -3.1873, 26.712, -61.788, 765.11, -5629.6, 12124.0),
    7: (-0.36352, -4.9778, 19.927, -53.567, -96.477, 1019.2, -2013.0),
    8: (-0.51363, -2.2207, 4.7435, -9.6097, 11.568, -6.8359, -0.54213),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, -0.015, None),
    (1.064, 0.472, 1.544),
    (-0.717, 0.162, None),
    (-0.266, 0.203, 1.651),  # 5
    (-0.457, 0.03, None),
    (0.728, 0.356, 1.544),
    (0.849, 0.396, None),
    (INF, 0.21, 1.517),
    (INF, 0.045, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9733452B2/example-1")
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
