"""Miniature camera lens, 4 elements, 2.79 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.07184, 0.32294, -6.4953, 58.2, -318.42, 1064.4, -2128.6, 2336.3, -1082.1),
    3: (0.0, -0.23279, -0.36678, 6.0063, -56.716, 304.5, -970.3, 1822.4, -1864.8, 801.84),
    4: (0.0, -0.39331, 0.46935, -2.6373, 17.113, -59.003, 135.33, -204.85, 182.35, -71.497),
    5: (16.8661, -0.2361, 0.4384, -3.4561, 23.156, -88.628, 213.37, -315.1, 258.74, -90.032),
    6: (9.595, 0.094432, -0.2445, -0.069304, -3.4803, 28.901, -93.488, 156.58, -134.2, 46.362),
    7: (-1.0, 0.76218, -2.5214, 7.0147, -15.154, 23.535, -24.858, 16.818, -6.5094, 1.0852),
    8: (0.0, -0.43252, 0.23437, 0.010013, -0.08651, 0.054692, -0.012903, -0.0014746, 0.0012591, -0.00016513),
    9: (-4.4314, -0.23096, 0.20909, -0.14778, 0.07559, -0.026606, 0.0058399, -0.00063677, 4.8036e-06, 3.5313e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.0718, None),  # 1
    (1.6345, 0.604, 1.55),
    (-14.9384, 0.2492, None),
    (74.4504, 0.23, 1.67),
    (3.9219, 0.283, None),  # 5
    (-3.3586, 0.821, 1.55),
    (-0.7329, 0.03, None),
    (2.72, 0.4308, 1.55),
    (0.6157, 0.5459, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.3716, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768353B2/embodiment-4")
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
