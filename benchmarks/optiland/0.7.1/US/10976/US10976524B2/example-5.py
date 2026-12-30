"""Wide-angle lens, 5 elements, 2.07 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (40.456, 0.258, -0.14963, 0.083934, -0.003273, -0.008439, -0.0059767),
    3: (0.27838, 0.4643, 0.13673, -0.62221, 0.99842, 2.9802, -5.4406),
    5: (-43.709, -0.054882, -0.4302, 1.0017, 2.8355, -39.76, 74.05),
    6: (-1.6326, -0.17254, 0.028502, -0.30929, -0.20548, 0.96324, -1.2711),
    7: (17.734, -0.28153, 0.33858, -0.52822, 0.42556, -0.22861, 0.03008),
    8: (-9.5885, -0.079775, 0.13949, -0.14965, 0.071005, -0.0092714, -0.0040156),
    9: (71.18, 0.057809, -0.021854, 0.060269, -0.054681, 0.023103, -0.0037836),
    10: (-2.4791, -0.026402, 0.010691, 0.013077, -0.010371, 0.010164, -0.0027739),
    11: (-32.02, -0.090988, -0.0070804, -0.00029019, 0.0076312, -0.0054486, 0.001071),
    12: (-5.0302, -0.090837, 0.028463, -0.0063725, 0.0007633, -5.6534e-05, 1.843e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (8.363, 0.344, 1.54),
    (2.002, 0.552, None),
    (INF, 0.007, None),
    (8.598, 0.811, 1.54),  # 5
    (-1.153, 0.053, None),
    (4.475, 0.311, 1.66),
    (1.778, 0.283, None),
    (-11.472, 0.953, 1.54),
    (-0.978, 0.26, None),  # 10
    (2.169, 0.46, 1.66),
    (0.824, 0.46, None),
    (INF, 0.21, 1.52),
    (INF, 0.4, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10976524B2/example-5")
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
