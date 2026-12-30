"""Projection television lens with liquid cooling, 90.31 mm F/1.02, lens 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, 1.92669e-06, -1.85054e-09, 5.75077e-13, -6.05405e-17),
    2: (1.5, 7.18758e-08, -4.05008e-10, 2.13188e-13, -1.6127e-17),
    3: (8.0, 2.07465e-06, 4.74347e-11, 6.19323e-14, -1.81834e-17),
    4: (8.3999996, 1.76511e-06, -2.71126e-10, 1.43099e-13, -2.74519e-17),
    8: (0.0, -3.7656e-07, 1.2034e-10, -3.00848e-14, 6.05881e-18),
    9: (-15.3, -2.64597e-07, 1.96982e-09, -1.17973e-12, 1.13858e-16),
    10: (0.0, 1.16291e-06, 1.80247e-09, -7.02182e-13, 1.9307e-17),
    11: (0.0, -1.59847e-06, 1.35363e-09, -6.40009e-13, 1.66139e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (85.301, 8.874, 1.49334),  # 1
    (248.1, 20.146, None),
    (-596.5, 9.2, 1.49334),
    (-590.0, 4.9334, None),
    (81.066, 22.7, 1.59137),  # 5
    (-235.0, 1.08, None),
    (-270.0, 4.0, 1.5889),
    (-450.0, 10.8, None),
    (18535.0, 8.4, 1.49334),
    (-241.19, 30.0, None),  # 10
    (-56.0, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5946142A/lens-2")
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
