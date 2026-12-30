"""Miniature camera lens, 4 elements, 5.35 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.4883, -0.00011, 0.001507, -0.00888, 0.005736, -0.00282),
    2: (43.08576, 0.020692, -0.06393, 0.0393, -0.01441, 0.002432),
    3: (-49.2982, 0.028161, -0.04916, 0.01995, -0.00188, 0.000501),
    4: (0.678874, 0.012905, 0.011324, -0.01302, 0.008676, -0.00064),
    5: (-6.54626, -0.06647, 0.011167, -0.00459, 0.007833, -0.00291),
    6: (-1.18536, 0.044177, -0.02335, 0.003699, 0.001794, -0.00044),
    7: (-1157.86, -0.03476, 0.005819, -0.00012, -0.00013, 9.03e-06),
    8: (-8.30334, -0.03358, 0.006455, -0.00113, 0.000106, -4.75e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.191319, 1.069028, 1.531131),  # 1
    (-9.30189, 0.03, None),
    (9.870309, 0.3, 1.631911),
    (2.900839, 0.926426, None),
    (-2.39165, 1.172785, 1.54347),  # 5
    (-1.26949, 0.03, None),
    (11.26586, 0.848696, 1.514612),
    (1.613242, 1.56052, None),
    (INF, 0.55, 1.5168),
    (INF, 0.15, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7859771B2/example-2")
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
