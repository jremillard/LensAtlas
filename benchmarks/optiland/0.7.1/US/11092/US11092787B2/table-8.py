"""Miniature camera lens, 7 elements, 0.97 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-50.0, 0.02354156, -0.008688458, 0.001518682, -0.0001477516, 7.627254e-06, -1.61879e-07),
    4: (-0.718664, -0.0009291956, 0.03264288, -0.03180591, 0.01218681, -0.002135592, 0.0001416321),
    5: (-7.090288, -0.02765559, 0.004254772, 0.0, 0.0, 0.0, 0.0),
    6: (-1.797228, 0.003079442, -0.001015506, 0.0, 0.0, 0.0, 0.0),
    8: (-6.622161, -0.04565041, -0.3072288, 0.8578687, -2.375742, 0.0, 0.0),
    9: (1.643386, -0.5247123, 1.894773, -3.426369, 2.22608, 0.0, 0.0),
    10: (-0.933139, -0.5503547, 2.741931, -5.372909, 3.528928, 0.0, 0.0),
    11: (98.782576, -0.1742088, 0.8380084, -1.176658, 0.710796, -0.1762279, 0.0),
    12: (-5.064939, -0.0102842, -0.04388381, 0.09351576, -0.05649321, 0.009817178, 0.0),
    13: (-49.920795, -0.08899414, 0.04717652, -0.1651805, 0.1656927, -0.03937151, 0.0),
    14: (-22.254027, -0.0605587, -0.4885888, 0.5420577, -0.3048819, 0.1185161, -0.0228753),
    15: (-1.464766, -0.2738894, 0.05407609, 0.0448928, -0.03859735, 0.01271113, -0.001697834),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.406, 1.2, 1.5168),  # 1
    (3.155, 1.87, None),
    (500.0, 0.55, 1.68946),
    (1.555, 1.41, None),
    (5.921, 1.48, 1.82943),  # 5
    (-3.314, 0.3, None),
    (INF, 0.04, None),
    (4.002, 0.77, 1.5441),
    (-1.401, 0.1, None),
    (-1.407, 0.4, 1.651),  # 10
    (10.15, 0.05, None),
    (2.134, 0.8, 1.5441),
    (-4.85, 0.07, None),
    (1.783, 0.45, 1.651),
    (1.402, 0.45, None),  # 15
    (INF, 0.11, 1.5168),
    (INF, 0.35, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11092787B2/table-8")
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
