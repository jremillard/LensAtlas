"""Miniature camera lens, 6 elements, 3.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.25388, 0.222876, -0.218793, 0.17717, -0.156149, 0.029398, -0.0207519),
    2: (10.0379, -0.0280306, 0.02138, -0.232063, 0.493699, -0.565306, 0.320589),
    4: (4.10838, 0.0214826, 0.023926, 0.232111, -0.819442, 1.42245, -0.699006),
    5: (-100.0, 0.009711, 0.00263865, 0.133729, -0.374732, 0.458355, -0.114126),
    6: (-1.0, -0.333382, -0.228386, 0.2902, -0.458529, 0.349471, 0.0),
    7: (16.9023, -0.179614, -0.0827328, 0.138007, -0.0509041, 0.0227092, 0.0),
    8: (5.27736, 0.0506869, 0.0791172, -0.218315, 0.29215, -0.171641, 0.0372514),
    9: (-0.389183, 0.00234692, 0.00171434, 2.87826e-05, 8.30047e-05, 0.0, 0.0),
    10: (0.337791, -0.00163988, -0.000798558, 0.000545696, 0.000473182, 0.0, 0.0),
    11: (-3.33275, -0.170905, 0.162961, -0.135624, 0.0700447, -0.0143196, 0.000560388),
    12: (-91.3443, -0.0249446, -0.0271157, 0.0123984, -0.000971335, -0.000160987, 1.9518e-05),
    13: (-8.31687, -0.0628862, 0.0194811, -0.00730192, 0.00168238, -0.000214675, 1.18682e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.56951, 0.531, 1.544),  # 1
    (-14.7989, -0.001, None),
    (INF, 0.079, None),
    (-8.2507, 0.252, 1.634),
    (9.1956, 0.451, None),  # 5
    (-7.194, 0.25, 1.634),
    (36.9645, 0.118, None),
    (-3.0533, 0.323, 1.544),
    (-2.99524, 0.1, None),
    (-2.9476, 0.808, 1.544),  # 10
    (-0.74331, 0.102, None),
    (-6.3287, 0.552, 1.535),
    (1.01274, 0.7, None),
    (INF, 0.21, 1.517),
    (INF, 0.539, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8310767B2/example-1")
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
