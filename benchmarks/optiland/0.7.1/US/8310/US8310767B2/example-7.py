"""Miniature camera lens, 6 elements, 4.62 mm, f/2.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.87635, 0.205995, -0.196195, 0.219875, -0.176655, 0.0725033, 0.00193584),
    3: (-1.0, 0.0320593, -0.0135654, -0.0921889, 0.158588, -0.260797, 0.14366),
    4: (0.0, -0.0256828, -0.0923026, 0.302357, -0.93619, 1.20853, -0.610749),
    5: (9.376, -0.0837171, -0.00622354, 0.120731, -0.340311, 0.413416, -0.218416),
    6: (-22.9638, 0.0200084, 0.0477555, 0.0539392, -0.0379585, -0.0109903, 0.0),
    7: (-90.0, 0.00559746, 0.0225417, 0.015873, 0.00205079, -0.00757434, 0.0),
    8: (0.0, -0.138324, -0.178541, 0.334573, -0.423081, 0.172894, 0.0),
    9: (0.0, -0.0824612, -0.140821, 0.119029, -0.0648582, 0.0184142, 0.0),
    10: (3.38423, 0.0432162, 0.0172458, -0.216545, 0.314339, -0.16716, 0.0321504),
    11: (-3.95812, -0.11532, 0.113247, -0.115218, 0.0676098, -0.0175127, 0.00142687),
    12: (1.31936, -0.0197175, -0.0306311, 0.0121401, -0.000735884, -0.000201747, 2.49989e-05),
    13: (-9.0632, -0.0631362, 0.0173972, -0.00637649, 0.00150506, -0.000202279, 1.16965e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.188, None),  # 1
    (1.800353, 0.868, 1.535),
    (-7.765433, 0.098, None),
    (-9.877914, 0.256, 1.633),
    (3.460516, 0.08, None),  # 5
    (6.785473, 0.318, 1.535),
    (11.373524, 0.499, None),
    (14.753545, 0.326, 1.53),
    (20.080348, 0.192, None),
    (-2.713527, 0.813, 1.583),  # 10
    (-1.090981, 0.384, None),
    (-4.820665, 0.381, 1.53),
    (1.64318, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.518, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8310767B2/example-7")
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
