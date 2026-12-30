"""Miniature camera lens, 5 elements, 2.435 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000844162, -7.51e-07, -1.3e-05, 8.87e-07),
    2: (-0.9256385, 0.010994601, 0.000590234, 0.00020566, -4.72e-05),
    3: (-0.4675223, 0.017766712, 0.004490741, -0.000538945, -1.91e-05),
    4: (0.0, 0.020306413, 0.002242534, 0.001926433, -9.66e-05),
    5: (1.499351, -0.018645327, -0.012840674, 0.004038897, -0.001603134),
    6: (-34.5342, -0.037031874, 0.016684016, -0.008666082, 0.002010511),
    8: (1.148442, -0.013270099, -0.017000495, 0.005022185, -0.001087914),
    9: (0.0, 0.023735484, -0.003058884, -0.013639973, 0.007954745),
    10: (-3.547558, 0.14135181, -0.10551235, 0.020628274, -0.000236901),
    11: (-1608.029, 0.17146971, -0.034919122, -0.017322265, 0.00742203),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.662486, 0.9739534, 1.535),  # 1
    (1.846327, 2.751026, None),
    (-2.06604, 0.456239, 1.544),
    (34.22386, 0.3403792, None),
    (2.631254, 1.414948, 1.589),  # 5
    (-4.447667, 0.4676587, None),
    (INF, -0.05252407, None),
    (2.153787, 0.953907, 1.544),
    (-3.023499, 0.1041318, None),
    (-2.004093, 0.4832932, 1.636),  # 10
    (-17.17553, 0.3, None),
    (INF, 0.21, 1.517),
    (INF, 2.3, None),
    (INF, 0.4, 1.517),
    (INF, 0.08561348, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9256052B2/table-1")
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
