"""Miniature camera lens, 6 elements, 4.535 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.486052, -0.04736959, 0.2252655, -0.4607237, 0.5300326, -0.3032658, 0.1108685, -0.07065496, 0.03579819),
    3: (0.0, -0.002662826, -0.02756643, 0.06297201, -0.01017412, -0.01873208, -0.004838716, 0.009964282, -0.002029884),
    4: (-6.651138, 0.03397578, -0.2902042, 0.6539294, -0.9684177, 0.9609424, -0.6113912, 0.2133919, -0.03767461),
    5: (-20.86481, 0.05390472, -0.08112521, 0.5605883, -1.223993, 1.347544, -0.7819827, 0.2085289, -0.01451134),
    6: (1.673968, 0.03098342, -0.1016831, -0.08043919, 0.5436782, -0.8070396, 0.5278226, -0.1244953, 0.000469601),
    7: (0.0, -0.1873971, 0.9102506, -2.690764, 4.788555, -5.589037, 4.235752, -1.922079, 0.3997674),
    8: (5.933558, -0.01781659, 0.03294899, 0.058141, -0.3315773, 0.4181951, -0.2197509, 0.03028683, 0.003960866),
    9: (-11.88113, 0.283586, -0.3907164, -0.08241134, 0.2807972, -0.1288506, 0.04630922, -0.02274705, 0.00471684),
    10: (-38.58625, 0.3324405, -0.2113678, -0.2362586, 0.1308282, 0.05838513, -0.03125027, -0.004434849, 0.002429582),
    11: (-51.00001, 0.1990467, -0.1208289, -0.1238662, 0.05794407, 0.02489031, -0.01048742, -0.001555971, 0.0006344253),
    12: (0.0, 0.1716799, -0.4884708, 0.266608, -0.004286719, -0.04425513, 0.02133392, -0.005242688, 0.0005568106),
    13: (-7.18465, 0.05179683, -0.2325857, 0.1978766, -0.0686746, 0.001245139, 0.006539876, -0.001933594, 0.0001826361),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.169, None),  # 1
    (1.8826, 0.653, 1.53391),
    (16.7286, 0.103, None),
    (5.1365, 0.35, 1.63351),
    (2.2251, 0.294, None),  # 5
    (5.0361, 0.558, 1.53391),
    (68.9726, 0.4, None),
    (-6.6232, 0.865, 1.53391),
    (-1.3426, 0.112, None),
    (-2.0771, 0.45, 1.63351),  # 10
    (-3.6313, 0.24, None),
    (-79.5581, 0.612, 1.53391),
    (1.5517, 0.7, None),
    (INF, 0.11, 1.51633),
    (INF, 0.095, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8941928B2/example-4")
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
