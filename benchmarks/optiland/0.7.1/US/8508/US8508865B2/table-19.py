"""US8508865B2/table-19: miniature camera lens, 4 elements, 3.588 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.588 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.605, 0.591, (1.544, 56.1)),
    (-6.488, 0.059, None),
    (32.195, 0.328, (1.64, 23.4)),
    (2.382, 0.766, None),  # 5
    (-2.324, 0.708, (1.544, 56.1)),
    (-0.831, 0.092, None),
    (3.935, 0.405, (1.544, 56.1)),
    (0.853, 0.5, None),
    (INF, 0.3, (1.517, 64.17)),  # 10
    (INF, 0.637, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0152, -2.0664e-03, 1.0595e-02, -3.7729e-02, -4.499e-02, 0.0),
    3: (-209.58, -4.5852e-02, -1.3148e-01, 1.7762e-01, -7.9581e-02, 0.0),
    4: (0.0, 8.4766e-02, -3.1854e-01, 5.0493e-01, -1.8427e-01, 0.0),
    5: (4.7693, 2.9417e-02, -1.18e-01, 1.6274e-01, -6.179e-02, 0.0),
    6: (-1.2324, 2.4613e-02, -1.2733e-01, 1.1343e-01, -7.2319e-02, 2.7387e-02),
    7: (-3.929, -1.2841e-01, 2.9907e-02, -4.2303e-03, 1.9925e-02, -5.4126e-03),
    8: (0.70111, -2.0809e-01, 6.7684e-02, 6.0232e-03, -8.0707e-03, 1.2528e-03),
    9: (-6.4745, -1.2755e-01, 5.1535e-02, -1.6822e-02, 3.4309e-03, -3.3817e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508865B2/table-19")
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
