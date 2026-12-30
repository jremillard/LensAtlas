"""Wide-angle lens, 5 elements, 2.76 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (20.0, -0.00011767, 1.2833e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-0.43015, -0.0018196, -5.2179e-05, -1.2811e-05, 0.0, 0.0, 0.0),
    3: (-0.21003, -0.00033061, -0.00039546, -0.00030942, -4.4022e-05, 0.0, 0.0),
    4: (11.264, 0.0017346, -0.0039254, 0.0010395, -9.8155e-05, 0.0, 0.0),
    6: (3.0, -0.13538, 0.057428, -0.096806, 0.083972, -0.028605, -0.0041125),
    7: (-14.786, 0.0027012, -0.032943, 0.02513, -0.0081186, 0.00084702, 0.0),
    8: (10.201, 0.0019689, -0.0084398, 0.0028277, -0.00081477, 2.0382e-05, 0.0),
    9: (-2.496, 0.0055701, -0.015904, 0.0056699, -0.00036829, -0.00027279, 4.7951e-05),
    10: (-8.0675, -0.033842, -0.00045293, 0.0031839, -0.00088013, 7.7073e-05, 0.0),
    11: (-4.0474, -0.044111, 0.010767, -0.0015507, 0.00010275, -4.181e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (152.905, 0.8, 1.544),  # 1
    (2.824, 4.266, None),
    (1.999, 0.893, 1.566),
    (14.068, 0.729, None),
    (INF, 0.66, None),  # 5
    (14.473, 0.463, 1.634),
    (2.455, 0.093, None),
    (5.904, 1.758, 1.566),
    (-1.665, 0.1, None),
    (1.909, 0.4, 1.634),  # 10
    (1.143, 1.2, None),
    (INF, 0.3, 1.516),
    (INF, 0.799, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8792185B2/example-10")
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
