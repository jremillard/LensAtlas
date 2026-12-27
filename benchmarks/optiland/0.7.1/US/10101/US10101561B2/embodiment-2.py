"""US10101561B2/embodiment-2: miniature camera lens, 5 elements, 3.38 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 3.38 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.217, None),  # 1
    (INF, -0.217, None),  # 2: stop
    (1.178, 0.479, (1.544, 56)),
    (8.738, 0.03, None),
    (32.18, 0.235, (1.65, 21.4)),  # 5
    (3.184, 0.302, None),
    (-349.718, 0.249, (1.65, 21.4)),
    (21.541, 0.398, None),
    (-6.868, 0.612, (1.544, 56)),
    (-1.184, 0.314, None),  # 10
    (24.842, 0.3, (1.544, 56)),
    (1.09, 0.363, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.425, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-7.6371, 5.5787e-01, -9.3531e-01, 1.4911e+00, -1.6239e+00, 9.6296e-01, -7.2646e-01),
    4: (119.14, -2.0178e-01, -3.632e-01, 6.1042e+00, -2.1073e+01, 2.8659e+01, -1.4563e+01),
    5: (-199.6, -8.895e-02, 1.8722e-01, 4.0242e+00, -1.5074e+01, 2.0373e+01, -9.3949e+00),
    6: (11.417, 2.7029e-02, 5.6596e-01, -1.2911e+00, 3.9048e+00, -7.0746e+00, 5.8512e+00),
    7: (-200.0, -2.9195e-01, -2.4059e-01, 1.5911e+00, -4.8907e+00, 8.1596e+00, -5.3296e+00),
    8: (-87.006, -2.0522e-01, -2.0239e-01, 7.6323e-01, -1.4413e+00, 1.7155e+00, -7.6326e-01),
    9: (15.175, 1.0931e-01, -1.5455e-01, 3.819e-03, 2.7054e-02, 6.659e-03, -4.13e-03),
    10: (-7.6482, -5.661e-02, 2.3393e-01, -3.5107e-01, 2.3983e-01, -7.927e-02, 1.009e-02),
    11: (-187.61, -1.2258e-01, -1.981e-02, 5.6925e-02, -2.319e-02, 3.863e-03, -2.4e-04),
    12: (-5.7726, -1.4497e-01, 7.4706e-02, -2.926e-02, 7.215e-03, -9.5e-04, 5.11e-05),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10101561B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
