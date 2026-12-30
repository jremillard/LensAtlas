"""Camera lens, 3 elements, 4.08 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-5.0691, 3.4526e-06, 0.20632, 1.471e-07, -0.091075, 0.0, -0.0060637, 0.0, 0.0055267),
    3: (-10.6253, -2.0968e-05, 0.089873, -1.272e-06, 0.10112, 0.0, -0.041842, 0.0, 0.011947),
    4: (-5.6459, -0.0063881, -0.015025, -0.039507, 0.0030357, 0.0044661, 0.00056364, -0.0021898, 0.0018562),
    5: (-9.8133, 0.040299, 0.022634, -0.11799, 0.035353, 0.026899, -0.01212, -0.005071, 0.0024476),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (1.4586, 1.2, 1.49023),
    (2.348, 0.81, None),
    (2.0914, 0.76, 1.49023),
    (2.7489, 1.3, None),  # 5
    (INF, 0.6, 1.5168),
    (INF, 0.004689619, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061696B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
