"""Symmetric wide-angle copying lens, 140 mm F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.1643e-08, -7.0937e-12, -9.6721e-15, 1.0735e-16, 0.0),
    2: (0.0, 6.5283e-19, 2.943e-19, 4.1994e-20, 4.422e-17, 2.0208e-19),
    16: (0.0, -6.5283e-19, -2.943e-19, -4.1994e-20, -4.422e-17, -2.0208e-19),
    17: (0.0, 3.1643e-08, 7.0937e-12, 9.6721e-15, -1.0735e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-375.697, 2.5, 1.584),  # 1
    (295.734, 0.6, None),
    (30.758, 7.338, 1.762),
    (55.308, 1.3, None),
    (39.296, 2.456, 1.683),  # 5
    (23.329, 2.765, None),
    (66.366, 3.426, 1.72),
    (146.95, 5.268, None),
    (INF, 5.268, None),
    (-146.95, 3.426, 1.72),  # 10
    (-66.366, 2.765, None),
    (-23.329, 2.456, 1.683),
    (-39.296, 1.3, None),
    (-55.308, 7.338, 1.762),
    (-30.758, 0.6, None),  # 15
    (-295.734, 2.5, 1.584),
    (375.697, 256.246, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-5")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
