"""US12287457B2/example-3: camera lens, 19 elements, 32.026 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25
EPD = 32.026 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-165.4235, 2.0, (1.58913, 61.13)),  # 1
    (38.02493, 11.171, None),
    (-78.90205, 1.86, (1.85896, 22.73)),
    (135.03359, 8.673, (1.883, 39.22)),
    (-125.34332, 0.388, None),  # 5
    (81.38853, 6.229, (1.98613, 16.48)),
    (-1164.55245, 2.0, None),
    (-176.2372, 5.057, (1.883, 39.22)),
    (-65.39636, 1.61, (1.60342, 38.03)),
    (117.84539, 1.449, None),  # 10
    (248.1296, 13.269, (1.62041, 60.29)),
    (-35.62036, 2.01, (1.5927, 35.31)),
    (-142.31708, 0.1, None),
    (226.48778, 3.068, (1.62041, 60.29)),
    (-2645.65433, 0.1, None),  # 15
    (86.52768, 3.52, (1.62041, 60.29)),
    (191.08772, 0.1, None),
    (75.79354, 3.706, (1.63854, 55.38)),
    (171.58105, 0.0, None),
    (33.82444, 14.858, (1.755, 52.32)),  # 20
    (-58.88844, 1.01, (1.74, 28.3)),
    (51.73381, 0.5, None),
    (61.33515, 1.3, (1.80518, 25.42)),
    (25.36951, 7.0, None),
    (INF, 10.596, None),  # 25: stop
    (-13.61427, 1.7, (1.68948, 31.02)),
    (-19.19138, 0.1, None),
    (141.72239, 5.0, (1.8707, 40.73)),
    (-34.64752, 1.22, (1.69895, 30.13)),
    (114.02867, 6.434, (1.883, 39.22)),  # 30
    (-30.99263, 1.5, None),
    (-125.00563, 1.3, (1.48749, 70.24)),
    (INF, 11.0, None),
    (INF, 2.15, (1.54763, 54.98)),
    (INF, 1.31, None),  # 35
    (INF, 0.7, (1.49784, 54.98)),
    (INF, 1.122, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    26: (0.0, 1.6825325e-04, -2.1553844e-06, 9.2157099e-08, -2.2926119e-09, 3.4857987e-11, -3.2821584e-13, 1.870182e-15, -5.8954769e-18, 7.8960041e-21),
    27: (0.0, 1.4660302e-04, -9.3570707e-07, 1.4440237e-08, 1.1596827e-10, -8.2569738e-12, 1.3298821e-13, -1.0460064e-15, 4.1491271e-18, -6.6428045e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12287457B2/example-3")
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
