"""Miniature camera lens, 6 elements, 4.54624 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.027, -0.008, -0.042, 0.035, -0.026),
    3: (22.826, -0.033, -0.019, -0.032, 0.022, -0.008),
    4: (48.822, -0.017, -0.004, -0.026, 0.026, -0.004),
    5: (-1.217, -0.021, 0.008, -0.015, 0.019, -0.005),
    6: (0.0, 0.029, -0.018, 0.012, 0.007, -0.003),
    7: (0.0, 0.033, -0.021, 0.011, -0.002, 0.001),
    8: (-4.365, -0.083, 0.061, -0.02, 0.009, -0.002),
    9: (-0.566, -0.026, 0.044, -0.015, 0.007, -0.001),
    10: (-4.491, -0.006, -0.001, 0.0, 0.0, 0.0),
    11: (-5.958, -0.003, -0.001, 0.0, 0.0, 0.0),
    12: (-6.787, -0.073, 0.026, -0.006, 0.001, 0.0),
    13: (-4.677, -0.05, 0.014, -0.003, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.03, None),  # 1
    (2.8893, 0.625, 1.547),
    (-7.347, 0.107, None),
    (-10.5861, 0.473, 1.547),
    (-2.437, 0.1, None),  # 5
    (-2.457, 0.412, 1.62),
    (-26.8284, 0.611, None),
    (-1.6147, 0.758, 1.547),
    (-1.8828, 0.1, None),
    (3.4703, 0.585, 1.547),  # 10
    (3.2632, 0.179, None),
    (2.0312, 0.813, 1.547),
    (1.5838, 0.324, None),
    (INF, 0.3, 1.519),
    (INF, 0.752, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9389394B2/table-3")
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
