"""US10107993B2/example-9: miniature camera lens, 5 elements, 0.7 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.7 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.416, 0.9, (1.883, 40.76)),  # 1
    (3.961, 3.4, None),
    (42.888, 1.71, (1.52559, 56.45)),
    (1.534, 1.65, None),
    (7.258, 2.3, (1.61421, 25.6)),  # 5
    (-4.038, 2.22, None),
    (INF, 0.32, None),  # 7: stop
    (2.919, 1.8, (1.52559, 56.45)),
    (-1.167, 0.2, None),
    (-2.863, 0.7, (1.61421, 25.6)),  # 10
    (-50.0, 0.3, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.3, None),
    (INF, 0.4, (1.51633, 64.14)),
    (INF, 0.11, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.30092e-02, -2.02235e-03, 1.14642e-04, -2.4055e-06),
    4: (-0.762, 4.83299e-03, -8.9054e-03, 1.10715e-03, -5.98191e-05),
    5: (0.0, 1.5435e-03, 9.26327e-04, -1.81763e-04, 6.66033e-06),
    6: (0.0, 1.1541e-02, -1.02216e-03, 4.7221e-05, -8.82448e-07),
    8: (0.0, -2.78987e-02, 1.66257e-03, 6.44183e-03, 3.43928e-03),
    9: (-0.835, 1.04148e-01, -2.37305e-02, -2.81227e-02, 1.72198e-02),
    10: (0.0, 5.29809e-02, -4.94964e-02, -2.17119e-02, 1.47986e-02),
    11: (0.0, 4.85141e-02, -5.19321e-02, 1.2507e-02, -1.024e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107993B2/example-9")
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
