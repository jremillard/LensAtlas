"""US9726867B2/example-6: wide-angle lens, 10 elements, 4.29 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 4.29 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.1682, 1.2557, (1.58313, 59.38)),  # 1
    (11.9367, 8.0002, None),
    (-40.9507, 1.1, (1.62041, 60.29)),
    (15.9873, 5.3628, None),
    (-239.6179, 3.6342, (1.59522, 67.74)),  # 5
    (14.2196, 4.8016, (1.7495, 35.28)),
    (-31.3549, 0.4611, None),
    (-21.2945, 0.7999, (1.717, 47.92)),
    (-255.3739, 13.8605, None),
    (INF, 8.7193, None),  # 10: stop
    (13.8831, 3.042, (1.497, 81.61)),
    (-651.6013, 0.6998, None),
    (87.6872, 0.7099, (1.48749, 70.23)),
    (9.0, 6.2592, (1.497, 81.54)),
    (-15.2321, 0.1002, None),  # 15
    (27.6832, 0.7099, (1.801, 34.97)),
    (8.3511, 5.0001, (1.497, 81.54)),
    (-55.9069, 7.1084, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 5.8366, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    11: (0.7030831, -2.0500246e-05, -6.2226932e-05, 1.6766528e-05, -2.2520806e-06, 6.2580122e-08, 7.7127363e-09, -8.9400754e-10),
    12: (-25.199601, 2.0792829e-04, -6.8472439e-05, 1.6969096e-05, -1.4947657e-06, -1.0046894e-07, 1.8371151e-08, -8.1008144e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9726867B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
