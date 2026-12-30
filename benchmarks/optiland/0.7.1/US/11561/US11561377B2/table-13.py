"""Miniature camera lens, 5 elements, 3.82 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0016064, 0.063233, -0.47831, 2.3037, -6.906, 12.738, -14.156, 8.647, -2.2538),
    2: (0.0, -0.13968, 0.015765, 0.544, -2.0668, 4.5264, -5.6689, 2.493, 1.6976, -1.5908),
    3: (0.0, -0.139, 0.30585, -0.083121, 1.6462, -12.408, 38.93, -64.441, 55.661, -19.729),
    4: (0.0, -0.013809, 0.41644, -1.3381, 9.5893, -44.375, 121.18, -192.44, 165.25, -58.738),
    5: (0.0, -0.262, -0.20514, 2.4202, -17.018, 68.371, -168.69, 249.28, -203.12, 70.428),
    6: (0.0, -0.21645, 0.012747, -0.3854, 1.8957, -5.6191, 9.824, -10.005, 5.4661, -1.2124),
    7: (0.0, 0.0077864, -0.12985, 0.27079, -0.40393, 0.3826, -0.23203, 0.086897, -0.017966, 0.0015499),
    8: (-2.3448, 0.060317, -0.088429, 0.098999, -0.01195, -0.039968, 0.028375, -0.0086208, 0.00128, -7.6004e-05),
    9: (0.0, -0.12401, 0.010931, 0.098344, -0.076338, 0.029345, -0.0067577, 0.00095133, -7.6019e-05, 2.6595e-06),
    10: (-1.0, -0.22703, 0.14492, -0.072621, 0.02697, -0.0072243, 0.0013292, -0.00015931, 1.1349e-05, -3.6762e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3168, 0.6178, 1.55),  # 1
    (5.0856, 0.0697, None),
    (-76.2, 0.22, 1.67),
    (5.9274, 0.3585, None),
    (-92.6, 0.3314, 1.55),  # 5
    (94.2, 0.4149, None),
    (-29.5563, 0.6068, 1.55),
    (-1.6727, 0.5313, None),
    (-2.4218, 0.3088, 1.54),
    (2.5902, 0.3082, None),  # 10
    (INF, 0.21, 1.52),
    (INF, 0.3826, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11561377B2/table-13")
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
