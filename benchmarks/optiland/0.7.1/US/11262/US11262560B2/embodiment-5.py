"""Infrared lens with four plastic lenses, 4 elements, 2.12 mm, f/1.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.94761, -0.055368, 0.23137, -0.48689, 0.55812, -0.8867, 0.44479),
    4: (8.8141, 0.025249, -0.047956, -0.89433, 1.6367, -1.1771, 0.30685),
    5: (-0.52281, 0.3492, -0.11737, -0.31405, 1.5572, -1.6281, 0.55967),
    6: (-0.39399, 0.35463, 0.04198, -0.59352, 2.3114, -2.5374, 0.84827),
    7: (1.5911, 0.19892, -0.4751, 0.40576, 0.38307, 0.28642, -0.69064),
    8: (-1.4492, -0.073689, 0.28784, -1.14, 2.8498, -2.8462, 1.3082),
    9: (-16.025, -0.12826, -0.11695, 0.42813, -0.83786, 0.77928, -0.27752),
    10: (-6.2754, -0.097963, -0.026043, -0.037361, 0.057882, -0.022174, -0.0026406),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.12, None),  # 1
    (INF, -0.12, None),
    (1.375, 0.608, 1.6229),
    (13.033, 0.172, None),
    (-1.323, 0.275, 1.6229),  # 5
    (-1.325, 0.207, None),
    (-2.008, 0.32, 1.6229),
    (-1.362, 0.029, None),
    (1.524, 0.307, 1.6229),
    (1.104, 0.446, None),  # 10
    (INF, 0.21, 1.51),
    (INF, 0.45, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11262560B2/embodiment-5")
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
