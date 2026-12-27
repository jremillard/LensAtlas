"""US9182572B2/embodiment-2: miniature camera lens, 5 elements, 3.09 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.09 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.337, 0.361, (1.544, 55.9)),  # 1
    (5.942, 0.018, None),
    (INF, 0.254, None),  # 3: stop
    (-1.69, 0.23, (1.633, 23.4)),
    (-6.129, 0.059, None),  # 5
    (2.139, 0.329, (1.53, 55.8)),
    (-18.857, 0.492, None),
    (-0.658, 0.261, (1.633, 23.4)),
    (-0.991, 0.03, None),
    (0.957, 0.75, (1.53, 55.8)),  # 10
    (1.105, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.429, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.98306, 5.3811e-03, 4.856e-01, -2.8029e+00, 7.1256e+00, -8.9347e+00, 1.7338e+00, 0.0),
    2: (-17.653, -2.0506e-02, -1.2159e+00, 8.283e+00, -3.487e+01, 6.4776e+01, -4.5727e+01, 0.0),
    4: (-3.0428, 1.3772e-02, -1.8917e+00, 1.1116e+01, -3.6134e+01, 5.4474e+01, -1.9627e+01, -2.0375e+01),
    5: (-96.173, 4.3758e-02, -2.7058e+00, 1.3369e+01, -3.1937e+01, 4.1297e+01, -2.626e+01, 6.0865e+00),
    6: (-3.5988, 1.7612e-01, -1.9289e+00, 5.2541e+00, -6.2452e+00, 7.1635e-01, 5.3957e+00, -4.089e+00),
    7: (-99.0, 2.8814e-01, 1.3144e-01, -3.6261e+00, 9.5438e+00, -1.1485e+01, 6.897e+00, -1.7526e+00),
    8: (-4.8046, 1.3266e-01, -4.9689e-02, 9.2936e-01, -4.5243e+00, 6.3418e+00, -3.3398e+00, 5.0261e-01),
    9: (-4.3835, -1.8054e-01, 8.465e-01, -9.8207e-01, -3.0185e-01, 1.2324e+00, -7.6618e-01, 1.5183e-01),
    10: (-8.7881, -1.0311e-01, 7.9984e-02, -7.8799e-02, 4.2369e-02, -1.144e-02, 1.5269e-03, -8.101e-05),
    11: (-4.8356, -9.6519e-02, 5.8686e-02, -3.2293e-02, 1.1349e-02, -2.4816e-03, 3.0209e-04, -1.5193e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182572B2/embodiment-2")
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
