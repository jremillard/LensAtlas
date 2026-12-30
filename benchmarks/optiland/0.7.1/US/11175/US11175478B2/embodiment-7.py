"""Miniature camera lens, 4 elements, 2.84 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.9721, -0.0016446, 0.16399, -0.40003, 0.65442, -0.66094, 0.35374, -0.078527),
    2: (-10.6088, -0.19206, 0.43607, -0.73724, 0.65316, -0.29339, 0.057066, -0.0038172),
    3: (-2.8231, -0.28608, 1.0255, -2.5405, 2.9818, -1.8353, 0.60909, -0.089349),
    4: (-5.4525, 0.3847, -0.64442, 0.61113, -0.80177, 1.0329, -0.67308, 0.17068),
    5: (-99.0, -0.44987, 1.665, -3.8802, 5.2092, -4.1578, 1.7964, -0.32306),
    6: (-27.7717, -0.96585, 2.3516, -4.3458, 5.0577, -3.5021, 1.2989, -0.19481),
    7: (-5.4787, 0.053331, -0.19085, 0.08763, -0.0030109, -0.0068361, 0.0017105, -0.00012985),
    8: (-0.8455, 0.13493, -0.33327, 0.24116, -0.10232, 0.025822, -0.0035038, 0.00019433),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7025, 0.3984, 1.62),  # 1
    (1.2358, 0.0755, None),
    (0.799, 0.4101, 1.53),
    (1.3507, 0.6605, None),
    (18.6909, 0.4209, 1.53),  # 5
    (1.0865, 0.1467, None),
    (0.6339, 0.8426, 1.53),
    (2.2512, 0.2975, None),
    (INF, 0.21, 1.52),
    (INF, 0.5378, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11175478B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))
