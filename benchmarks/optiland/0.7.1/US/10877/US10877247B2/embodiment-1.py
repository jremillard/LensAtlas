"""Miniature camera lens, 6 elements, 4.312 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.072648, -0.014558628, -0.004578928, -0.01632749, 0.012781127, -0.009661019, 0.005280811, -0.00162),
    2: (8.4037, -0.019908903, -0.048105509, 0.033158915, 0.004145459, -0.012596203, 0.004705656, -0.00127715),
    3: (3.6468, 0.018952334, -0.027611857, 0.011434732, 0.042507405, -0.025962315, -0.001255937, 0.001407825),
    4: (-439.72, -0.028156977, 0.015441366, -0.13345169, 0.07124453, 0.015610237, -0.013313814, 0.000633646),
    5: (-0.93374, -0.12932456, 0.004346408, -0.039754292, -0.034326624, 0.086394375, -0.0323435, 0.002377272),
    6: (-10.264, -0.01601298, 0.043764883, -0.12395516, 0.19218386, -0.13059898, 0.032972002, 0.001686358),
    7: (-66.497, 0.00386363, -0.016683589, 0.068486114, -0.057482917, -0.004114463, 0.0243, -0.00902),
    8: (-833.15, 0.002306936, -0.073276908, 0.12383397, -0.098937897, 0.041629276, -0.00651, -0.000189),
    9: (-27.546, 0.13425762, -0.2901182, 0.39150532, -0.43925488, 0.305, -0.116, 0.0178),
    10: (-16.653, -0.092340556, 0.20955079, -0.26338406, 0.174, -0.0652, 0.0127, -0.000991),
    11: (-16.626, -0.092340556, 0.03130561, -0.003184298, 2.51244e-05, 4.24399e-05, 1.9e-06, -1.01e-06),
    12: (-4.6995, -0.13617166, 0.015469498, -0.00268268, 0.000187, 2.96e-06, -6.37e-07, -7.63e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.987, 0.397, 1.603),  # 1
    (4.174, 0.024, None),
    (4.31, 0.561, 1.544),
    (14.811, 0.043, None),
    (5.069, 0.22, 1.639),  # 5
    (2.465, 0.229, None),
    (8.489, 0.733, 1.7521),
    (-18.689, 0.457, None),
    (-3.402, 0.423, 1.65),
    (-11.087, 0.059, None),  # 10
    (1.818, 1.102, 1.535),
    (1.492, 0.442, None),
    (INF, 0.21, 1.5168),
    (INF, 0.435, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10877247B2/embodiment-1")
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
