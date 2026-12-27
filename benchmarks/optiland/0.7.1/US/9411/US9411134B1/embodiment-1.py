"""US9411134B1/embodiment-1: miniature camera lens, 5 elements, 2.85 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.104, None),  # 1: stop
    (1.201, 0.2, (1.634, 23.8)),
    (1.074, 0.084, None),
    (1.929, 0.469, (1.544, 55.9)),
    (-1.754, 0.03, None),  # 5
    (8.87, 0.24, (1.634, 23.8)),
    (2.472, 0.449, None),
    (-1.081, 0.46, (1.634, 23.8)),
    (-1.924, 0.03, None),
    (1.145, 0.759, (1.535, 55.7)),  # 10
    (1.31, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.7812, 2.4356e-02, -1.2956e-01, -1.2907e+00, 1.8998e+00, -2.0658e+00, 3.6984e-10, -8.1921e-11),
    3: (-3.1534, 1.0301e-02, -5.5806e-02, -1.0913e+00, 2.4914e-01, -5.8373e-01, -4.0036e-09, -1.0047e-09),
    4: (-11.041, 4.6221e-02, 3.2843e-01, -8.1667e-01, 6.4091e-01, 4.8181e-01, -8.9488e-01, -1.1058e-08),
    5: (-6.1364, -2.7699e-01, -9.4722e-02, 1.8323e+00, 1.2848e+00, -2.5858e+01, 6.3397e+01, -4.673e+01),
    6: (-1.0, -1.8494e-01, 1.812e-02, 5.4499e-01, -1.4629e+00, 2.098e+00, -1.5004e+00, -1.6517e-08),
    7: (-7.0093, -1.5008e-02, -1.0619e-01, -5.1237e-01, 1.2096e+00, -1.015e+00, 1.9554e-01, 4.279e-08),
    8: (-12.245, -3.6623e-01, 1.9279e+00, -1.145e+01, 4.1045e+01, -8.3254e+01, 8.5042e+01, -3.3919e+01),
    9: (-1.323, -3.7425e-02, -6.4007e-02, -4.2644e-01, 2.6489e+00, -4.5272e+00, 3.2597e+00, -8.5304e-01),
    10: (-10.442, 3.2021e-02, -7.6764e-01, 1.4524e+00, -1.4337e+00, 8.3083e-01, -2.7685e-01, 4.0936e-02),
    11: (-1.9561, -1.8302e-01, 2.0575e-02, 4.7751e-02, -3.6811e-02, 1.2278e-02, -2.0823e-03, 1.4127e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411134B1/embodiment-1")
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
