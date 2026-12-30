"""Wide-angle lens, 6 elements, 2.71 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0588, -0.00088434, -0.0015726, 0.00011048, 3.7551e-07, -1.837e-07, 0.0, 0.0),
    2: (-0.81257, 0.014975, -0.0042952, 0.0016034, -0.00044529, 2.5238e-06, 0.0, 0.0),
    3: (-46.198, -0.019759, 0.0054733, -0.0031337, 0.00096903, -8.9426e-05, 0.0, 0.0),
    4: (-14.948, -0.021492, 0.026173, -0.0085159, -0.00012224, 0.0013053, 0.0, 0.0),
    5: (-0.54531, -0.021103, 0.047372, -0.046904, 0.027012, -0.0060121, 0.0, 0.0),
    6: (-1.0335, 0.019215, -0.037339, 0.045299, -0.025749, 0.0052185, 0.0, 0.0),
    8: (-90.0, -0.04087, 0.029183, -0.046473, 0.017584, -0.00024297, -9.0607e-20, 6.4995e-08),
    9: (-11.422, 0.019842, -0.00047811, -0.0084828, 0.0072875, -0.0027748, 0.00054299, -7.6831e-09),
    10: (45.602, -0.015516, 0.010807, -0.0028079, 0.00049193, -9.4089e-05, -1.0342e-19, 0.0),
    11: (-0.51371, 0.0047904, 0.0031473, -0.00081411, 0.00054626, -0.00012208, 1.434e-06, 0.0),
    12: (0.36804, -0.01682, 0.0035491, 0.00061363, -0.00021887, 3.7078e-05, -2.4888e-06, 0.0),
    13: (-3.8244, -0.0035957, -0.0010185, 9.6735e-05, 1.0464e-05, -3.038e-06, 2.6933e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.99, 0.969, 1.544),  # 1
    (1.117, 2.008, None),
    (-8.933, 1.378, 1.639),
    (-12.707, 0.1, None),
    (2.257, 1.106, 1.544),  # 5
    (-2.749, -0.079, None),
    (INF, 0.366, None),
    (10.204, 0.48, 1.66),
    (2.68, 0.481, None),
    (14.014, 0.94, 1.544),  # 10
    (-3.317, 1.066, None),
    (-2.961, 0.877, 1.639),
    (-6.485, 0.25, None),
    (INF, 0.21, 1.517),
    (INF, 0.602, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715088B1/example-8")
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
