"""Wide-angle lens, 5 elements, 2.09 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-49.228, 0.36977, -0.40806, 0.53605, -0.53612, 0.35957, -0.13466, 0.019871),
    3: (-39.194, 0.64964, -0.209, -1.8776, 10.298, -23.093, 26.299, -11.908),
    5: (13.656, 0.011348, -0.95845, 9.3167, -58.373, 206.85, -397.07, 318.16),
    6: (-0.80403, 0.17053, -1.0982, 3.6285, -8.6111, 12.808, -11.19, 4.1718),
    7: (-7.2602, -0.053199, -0.61328, 2.2338, -4.9285, 6.4178, -4.6486, 1.3784),
    8: (-1.6499, -0.21046, 0.20871, -0.22014, 0.2244, -0.19168, 0.096602, -0.020528),
    9: (4.0815, 0.18223, -0.41094, 0.67951, -0.56707, 0.252, -0.054213, 0.0033881),
    10: (-1.3301, 0.12122, -0.18582, 0.085215, 0.062639, -0.053, 0.010296, -0.00010075),
    11: (-18.272, -0.084584, -0.25275, 0.34693, -0.21469, 0.070512, -0.011662, 0.00076188),
    12: (-4.094, -0.17344, 0.084718, -0.025996, 0.0044602, -0.00032383, -1.6538e-05, 3.112e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-3.288, 0.296, 1.54),
    (41.328, 0.692, None),
    (INF, -0.01, None),
    (3.878, 0.942, 1.54),  # 5
    (-1.19, 0.03, None),
    (3.077, 0.26, 1.66),
    (1.519, 0.399, None),
    (-3.494, 0.85, 1.54),
    (-0.98, 0.068, None),  # 10
    (1.8, 0.498, 1.66),
    (0.787, 0.502, None),
    (INF, 0.21, 1.52),
    (INF, 0.38, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10976524B2/embodiment-6")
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
