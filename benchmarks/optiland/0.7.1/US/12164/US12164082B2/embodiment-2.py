"""Miniature camera lens, 7 elements, 1.68 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (29.8481, 0.62383, -0.95529, 1.5241, -1.6288, 0.79303, 0.0, 0.0),
    2: (0.0, 1.2998, -1.4966, 8.0049, -14.764, 21.373, 0.0, 0.0),
    3: (15.8091, 0.25988, -0.58269, -1.9409, 3.958, 0.0, 0.0, 0.0),
    4: (8.3084, -1.119, 1.3706, -6.7664, 12.362, -6.3627, 0.0, 0.0),
    5: (0.5518, -1.0084, 0.7786, -2.132, -7.4121, 34.4, -28.431, 0.0),
    6: (-15.5436, -0.4967, 0.30424, -0.11227, -0.18546, 0.46664, 0.0, 0.0),
    7: (6.8476, -0.24631, 0.1426, 0.25112, -0.37874, -0.066708, 0.15041, 0.0),
    8: (-0.6165, -0.20004, 0.38296, 0.98488, -3.0293, 3.5411, -2.369, 0.74579),
    9: (0.3762, -0.51626, 1.454, 0.78669, -5.7421, 8.1463, -5.5246, 1.524),
    10: (-0.3012, -0.078867, 1.0124, -3.1818, 6.2033, -6.9196, 4.0203, -0.92348),
    11: (0.0, 0.99401, -2.2402, 0.54278, 3.1853, -5.7806, 4.3671, -1.2133),
    12: (-19.4967, 1.3133, -3.85, 5.2951, -4.2156, 1.9754, -0.50431, 0.05376),
    13: (-0.953, -0.6597, -1.4255, 4.0609, -4.267, 2.3152, -0.64656, 0.073563),
    14: (-1.6311, -0.98023, 1.0506, -0.67079, 0.26285, -0.060535, 0.0062029, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (50.0, 0.305, 1.78),  # 1
    (2.1502, 0.1838, None),
    (3.1092, 0.5991, 1.55),
    (-3.9116, 0.0508, None),
    (8.0682, 0.25, 1.67),  # 5
    (5.7023, 0.05, None),
    (2.9624, 0.8501, 1.67),
    (-1.0744, 0.03, None),
    (-1.3052, 0.25, 1.67),
    (-1.3428, 0.03, None),  # 10
    (-6.1924, 0.25, 1.67),
    (4.7831, 0.0318, None),
    (0.7251, 0.29, 1.54),
    (0.5234, 0.5084, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 0.3, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12164082B2/embodiment-2")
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
