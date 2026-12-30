"""Optical disc lens, 3 elements, 7.6048 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1  # not given in the patent
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, -4.936394e-05, -3.001336e-07, -1.000256e-09, -1.059663e-10, -2.80789e-13, -7.332009e-16, -6.233333e-19, 6.107049e-21, 4.320587e-22),
    5: (0.0, -0.0001104469, -3.780094e-06, -6.167017e-08, -1.300227e-09, -2.982336e-11, -7.112806e-13, -1.737936e-14, -4.316437e-16, -1.084928e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.37464, 1.89738, 1.4898),  # 1
    (-6.27888, 16.26108, None),
    (13.758418, 3.15214, 1.4898),
    (-29.54528, 0.63246, None),
    (5.972048, 6.55066, 1.4898),  # 5
    (17.36852, 3.67839, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3936154A/embodiment-2")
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
