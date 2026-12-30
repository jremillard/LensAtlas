"""Wide-angle lens, 5 elements, 1.75 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.246228, -0.091476, -0.027202, 0.156316, -0.112267, 0.021039, 0.0),
    2: (0.0, 0.477183, 0.126439, 0.318774, -3.522727, 14.846437, -16.241587, 0.0),
    3: (-96.80463, -0.214778, 0.013139, -4.923829, 21.048482, -42.36313, -9.824457, 0.0),
    4: (1.91204, -0.61836, 2.565187, -9.702858, 23.019022, -31.387772, 15.776506, 0.0),
    5: (0.0, -0.894138, 2.419177, -5.702367, 9.507186, -9.089895, 3.671254, 0.0),
    6: (-1.55644, -0.375929, 0.618328, -0.829356, 0.798591, -0.49798, 0.134589, 0.0),
    7: (99.0, 0.283148, -0.613361, 1.057906, -1.108043, 0.658226, -0.167942, 0.0),
    8: (-0.77008, 0.662606, -1.302372, 2.207116, -2.301321, 1.410241, -0.352595, 0.0),
    9: (0.0, -0.738227, 0.587993, -0.951832, 1.279264, -1.108475, 0.522214, -0.102222),
    10: (-3.63303, -0.271495, 0.191432, -0.098564, 0.031833, -0.006221, 0.000645, -2.7e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8701, 0.3481, 1.661),  # 1
    (1.5466, 0.5749, None),
    (10.2832, 0.5834, 1.544),
    (-1.4184, 0.1052, None),
    (2.8627, 0.23, 1.661),  # 5
    (1.8154, 0.1086, None),
    (74.0595, 0.95, 1.544),
    (-0.7222, 0.03, None),
    (1.3105, 0.3556, 1.661),
    (0.5525, 0.3592, None),  # 10
    (INF, 0.21, 1.517),
    (INF, 0.6386, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11500182B2/example-3")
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
