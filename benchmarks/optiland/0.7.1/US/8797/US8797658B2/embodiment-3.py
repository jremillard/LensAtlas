"""Miniature camera lens, 3 elements, 1.57 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.425, 0.041692, 0.40364, -13.354, -45.796, 146.74, 0.0, 0.0),
    3: (-1.0, -0.91365, -3.6568, 6.809, -254.74, 901.07, 0.0, 0.0),
    4: (-0.75782, -0.49133, -22.217, 268.19, -1719.3, 4320.0, 0.0, 0.0),
    5: (1.7359, -1.9236, 10.152, -27.468, 82.052, -109.4, 73.301, 0.0),
    6: (-3.0988, -2.3795, 5.6827, -8.1379, 6.6061, -2.1887, 0.0, 0.0),
    7: (-2.458, -1.4298, 2.7731, -3.4201, 1.7988, 0.46538, -1.0807, 0.39808),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.038, None),  # 1
    (0.799, 0.346, 1.544),
    (-9.762, 0.222, None),
    (-0.756, 0.388, 1.64),
    (-1.338, 0.158, None),  # 5
    (0.606, 0.349, 1.544),
    (0.57, 0.3, None),
    (INF, 0.15, 1.517),
    (INF, 0.157, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8797658B2/embodiment-3")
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
