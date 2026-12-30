"""Miniature camera lens, 6 elements, 7.5 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.708, 0.0354, -0.01586, 0.04963, -0.08328, 0.08732, -0.05733, 0.0229, -0.00509, 0.00048),
    2: (-8.3, -0.1279, 0.4675, -1.023, 1.487, -1.406, 0.8422, -0.3079, 0.06278, -0.00548),
    3: (-8.148, -0.1595, 0.5207, -1.111, 1.607, -1.441, 0.7594, -0.2148, 0.02503, 0.0001),
    4: (4.367, -0.08842, 0.3128, -1.06, 2.736, -4.69, 5.451, -4.107, 1.784, -0.3358),
    5: (-2.018, -0.08868, 0.2726, -0.9817, 2.751, -4.833, 5.502, -4.02, 1.713, -0.3247),
    6: (-7.313, -0.07176, 0.2457, -0.8655, 2.419, -4.152, 4.385, -2.809, 0.9932, -0.1487),
    7: (-4.9, -0.2274, -0.0076, 0.6331, -2.144, 4.378, -5.536, 4.156, -1.691, 0.2837),
    8: (-8.399, -0.1266, 0.09693, 0.0264, -0.1307, 0.2458, -0.2633, 0.1519, -0.04525, 0.00563),
    9: (-6.931, -0.02218, 0.00778, 0.03852, -0.1618, 0.2103, -0.1413, 0.05717, -0.01377, 0.00152),
    10: (-1.017, -0.00639, -0.2256, 0.5482, -0.8317, 0.7549, -0.41, 0.1328, -0.02398, 0.00187),
    11: (6.882, -0.07949, -0.1658, 0.2059, -0.1417, 0.103, -0.05713, 0.01784, -0.00272, 0.00015),
    12: (8.617, -0.1125, 0.09102, -0.2842, 0.4408, -0.3479, 0.1575, -0.04181, 0.00608, -0.00038),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.855, 1.21, 1.54),  # 1
    (994.0, 0.03, None),
    (9.375, 0.23, 1.66),
    (3.489, 0.262, None),
    (6.627, 0.23, 1.64),  # 5
    (4.766, 1.248, None),
    (7.385, 0.329, 1.54),
    (2.249, 1.017, None),
    (-5.708, 0.601, 1.64),
    (-4.088, 0.03, None),  # 10
    (-8.233, 0.372, 1.54),
    (-36.045, 0.38, None),
    (INF, 0.11, None),
    (INF, 0.35, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12276864B2/table-13")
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
