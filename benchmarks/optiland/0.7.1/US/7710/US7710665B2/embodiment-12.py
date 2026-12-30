"""Miniature camera lens, 5 elements, 5.703 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.503257, -0.00057715464, -0.0015043447, 2.17141615e-05, -0.0003521768, 0.0, 0.0),
    2: (-2.1566473, 0.0010652303, -0.0010862864, -0.00033753821, -0.0001945383, 0.0, 0.0),
    7: (-6.427966, -0.0027020876, -0.0043560208, 0.00241747197, 7.9775377e-05, -6.0289779e-05, 0.0),
    8: (-4.620452, -0.064969274, 0.024603015, -0.0054739765, 0.00066075937, 3.34774169e-05, 0.0),
    9: (-274.99038, -0.038480857, 0.0018837664, 0.0045889099, -0.0018543626, 0.000293054803, -1.633359e-05),
    10: (-8.229646, -0.028248956, 0.005382257, -0.0007357206, 4.7602796e-05, -1.2907503e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.588, 1.16, 1.583),  # 1
    (-9.332, 0.06, None),
    (-59.298, 0.74, 1.697),
    (-3.022, 0.05, None),
    (-3.023, 0.52, 1.626),  # 5
    (4.141, 0.55, None),
    (-8.142, 1.5, 1.53),
    (-1.3, 0.1, None),
    (-6.713, 1.04, 1.53),
    (1.943, 1.0, None),  # 10
    (INF, 0.145, 1.517),
    (INF, 0.74, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7710665B2/embodiment-12")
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
