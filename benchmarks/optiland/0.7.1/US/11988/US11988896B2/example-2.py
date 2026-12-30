"""Camera lens, 7 elements, 6.21249 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.925, -0.017, 0.169, -0.603, 1.381, -2.137, 2.321, -1.811, 1.026, -0.423),
    2: (21.109, -0.039, 0.081, -0.223, 0.57, -1.069, 1.42, -1.354, 0.937, -0.472),
    3: (16.894, -0.049, 0.083, -0.229, 0.735, -1.752, 2.904, -3.406, 2.874, -1.755),
    4: (3.315, -0.017, 0.018, -0.05, 0.365, -1.343, 3.02, -4.619, 5.025, -3.94),
    5: (-95.0, 0.021, -0.422, 3.041, -13.574, 40.349, -83.357, 122.81, -130.759, 100.828),
    6: (95.0, -0.016, -0.039, 0.247, -0.86, 1.903, -2.801, 2.74, -1.699, 0.543),
    7: (57.741, -0.026, -0.34, 1.956, -6.857, 16.065, -26.358, 31.048, -26.561, 16.511),
    8: (53.224, -0.06, 0.059, -0.208, 0.587, -1.16, 1.596, -1.556, 1.091, -0.552),
    9: (7.908, -0.076, 0.064, -0.077, 0.11, -0.136, 0.121, -0.077, 0.035, -0.011),
    10: (-95.0, -0.092, 0.057, -0.058, 0.072, -0.073, 0.054, -0.028, 0.011, -0.003),
    11: (-7.008, 0.006, -0.021, 0.016, -0.009, 0.004, -0.001, 0.0, 0.0, 0.0),
    12: (-8.997, 0.043, -0.032, 0.013, -0.002, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-8.9, -0.041, -0.008, 0.013, -0.005, 0.001, 0.0, 0.0, 0.0, 0.0),
    14: (-19.481, -0.003, -0.022, 0.014, -0.005, 0.001, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.29427, 1.023, 1.5459),  # 1
    (9.38213, 0.0628204, None),
    (6.86138, 0.26, 1.6776),
    (3.86409, 0.385873, None),
    (36.4843, 0.388203, 1.6187),  # 5
    (-754.986, 0.299696, None),
    (28.8125, 0.280109, 1.6776),
    (14.8574, 0.686178, None),
    (10.1998, 0.396608, 1.5704),
    (7.24956, 0.420097, None),  # 10
    (2.85191, 0.672962, 1.5459),
    (13.7016, 0.708767, None),
    (-11.9845, 0.603752, 1.5459),
    (3.3455, 0.339027, None),
    (INF, 0.21, 1.5183),  # 15
    (INF, 0.462911, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11988896B2/example-2")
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
