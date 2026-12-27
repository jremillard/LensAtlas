"""US8508865B2/table-21: miniature camera lens, 4 elements, 3.329 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.329 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.592, 0.564, (1.544, 56.1)),
    (-5.762, 0.053, None),
    (42.135, 0.316, (1.64, 23.4)),
    (2.374, 0.767, None),  # 5
    (-2.179, 0.492, (1.544, 56.1)),
    (-0.907, 0.11, None),
    (2.701, 0.441, (1.544, 56.1)),
    (0.889, 0.5, None),
    (INF, 0.3, (1.517, 64.17)),  # 10
    (INF, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.63815, 9.4466e-03, -7.3373e-03, -4.9611e-02, -2.8483e-02, 0.0),
    3: (-179.01, -1.2458e-02, -9.2264e-02, 7.2402e-02, -1.4473e-01, 0.0),
    4: (0.0, 9.1625e-02, -2.7859e-01, 4.4349e-01, -2.8324e-01, 0.0),
    5: (3.6841, 1.0454e-02, -1.5106e-01, 2.9154e-01, -1.6937e-01, 0.0),
    6: (-0.67099, 1.8272e-02, -1.2868e-01, 1.1018e-01, -7.8183e-02, 2.2703e-02),
    7: (-4.1203, -1.238e-01, 3.3845e-02, -1.7766e-03, 2.1553e-02, -3.7712e-03),
    8: (0.42483, -2.0982e-01, 6.7191e-02, 5.8575e-03, -8.1374e-03, 1.2226e-03),
    9: (-5.7083, -1.2605e-01, 5.1304e-02, -1.6844e-02, 3.4223e-03, -3.4031e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508865B2/table-21")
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
