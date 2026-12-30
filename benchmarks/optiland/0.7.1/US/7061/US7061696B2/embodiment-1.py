"""Camera lens, 3 elements, 3.94 mm, f/4. Optiland 0.7.1.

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
    2: (-5.0691, 0.0, 0.20632, 0.0, -0.091075, 0.0, -0.0060637, 0.0, 0.0055267),
    3: (-10.6249, 0.0, 0.089875, 0.0, 0.10112, 0.0, -0.041842, 0.0, 0.011947),
    4: (-5.6459, -0.0063908, -0.015026, -0.03951, 0.0030353, 0.0044656, 0.00056359, -0.0021899, 0.0018562),
    5: (-9.8133, 0.0403, 0.022635, -0.11799, 0.035354, 0.026899, -0.01212, -0.0050708, 0.0024476),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (1.4638, 1.18, 1.50614),
    (2.3464, 0.82, None),
    (2.0905, 0.77, 1.50614),
    (2.7466, 1.18, None),  # 5
    (INF, 0.6, 1.5168),
    (INF, 0.03594698, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061696B2/embodiment-1")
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
