"""US9170406B2/example-2: wide-angle lens, 27 elements, 10.35 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 32
EPD = 10.35 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (470.9983, 4.0, (1.8, 48)),  # 1
    (41.0589, 16.094, None),
    (62.9792, 3.0, (1.776, 50.4)),
    (31.0924, 20.179, None),
    (-73.6227, 1.252, (1.84458, 36.04)),  # 5
    (82.0299, 4.685, (1.88, 21)),
    (143.1938, 2.274, None),
    (763.0652, 11.508, (1.71089, 55.96)),
    (140.4752, 0.798, None),
    (132.9438, 13.678, (1.84275, 43.73)),  # 10
    (-72.795, 1.0, None),
    (253.891, 13.179, (1.435, 67.21)),
    (-53.1753, 0.15, None),
    (-52.8532, 1.2, (1.88, 32.17)),
    (-116.7888, 0.15, None),  # 15
    (118.3431, 6.071, (1.88, 40)),
    (56.2979, 11.362, (1.53101, 52.25)),
    (-648.8113, 9.61, None),
    (-171.1832, 7.742, (1.44404, 88.61)),
    (-57.1931, 0.15, None),  # 20
    (210.5396, 6.067, (1.46646, 85.16)),
    (-150.097, 1.5, None),
    (54.3153, 1.2, (1.59383, 65.57)),
    (28.1405, 5.854, None),
    (-207.0111, 1.2, (1.75207, 52.79)),  # 25
    (48.3708, 12.41, None),
    (83.8563, 2.824, (1.88, 38.77)),
    (-562.6506, 29.51, None),
    (-40.7044, 1.2, (1.54852, 62.82)),
    (72.9617, 3.402, (1.88, 40)),  # 30
    (-158.1955, 22.12, None),
    (INF, 0.15, None),  # 32: stop
    (239.6311, 2.535, (1.48512, 82.29)),
    (-129.7054, 0.401, None),
    (97.7861, 2.06, (1.7223, 28.89)),  # 35
    (407.6609, 16.026, None),
    (111.6274, 4.896, (1.50065, 79.9)),
    (-28.9338, 1.2, (1.66944, 48.47)),
    (-148.9545, 17.316, None),
    (55.8637, 4.799, (1.57443, 68.55)),  # 40
    (-43.233, 0.15, None),
    (44.2412, 6.159, (1.59816, 64.85)),
    (-24.1805, 1.2, (1.88, 40)),
    (22.879, 1.526, None),
    (43.065, 7.48, (1.48644, 57.54)),  # 45
    (-16.275, 1.2, (1.88, 40)),
    (655.6435, 2.71, None),
    (177.0823, 8.628, (1.56751, 69.61)),
    (-22.1327, 0.0, None),
    (INF, 3.7, (1.51633, 64.14)),  # 50
    (INF, 29.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.296267e-06, -2.221908e-09, 1.1780648e-12, -3.4984459e-16, 5.2002804e-20),
    3: (0.0, -4.0589178e-06, -4.4212017e-10, 1.9297163e-12, -1.0397768e-15, 1.9212938e-19),
    23: (0.0, 1.4059522e-06, 1.6091609e-09, -4.6706923e-12, 1.0485605e-14, -7.9038595e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9170406B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
