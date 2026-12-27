"""US9411134B1/embodiment-4: miniature camera lens, 5 elements, 2.81 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.81 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.164, None),  # 1: stop
    (1.201, 0.24, (1.6, 60)),
    (1.069, 0.17, None),
    (1.754, 0.48, (1.6, 60)),
    (-2.501, 0.03, None),  # 5
    (3.834, 0.24, (1.62, 30)),
    (1.233, 0.294, None),
    (-6.519, 0.462, (1.535, 55.7)),
    (10.328, 0.184, None),
    (1.044, 0.749, (1.6, 60)),  # 10
    (1.33, 0.6, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.227, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.1849, 2.4324e-02, -9.7119e-03, -5.3454e-01, 1.2302e+00, -2.0921e+00, 2.063e+00, -1.1526e+00),
    3: (-3.7931, 4.9079e-02, -2.1026e-01, -1.4743e-01, 7.8287e-02, -2.2311e-01, 0.0, 0.0),
    4: (-2.9015, -3.1555e-02, 1.4689e-02, -1.5293e-01, 2.0792e-01, 3.1808e-01, -6.3274e-01, 0.0),
    5: (-80.808, -4.7517e-01, 1.5643e+00, -3.6692e+00, 3.8597e+00, 3.003e+00, -8.5497e+00, 4.1434e+00),
    6: (-1.0, -2.1844e-01, -9.1888e-02, 8.0042e-01, -3.5121e+00, 9.4048e+00, -1.1046e+01, 4.4894e+00),
    7: (-7.0079, 7.9404e-02, -2.954e-02, -5.1235e-01, 1.2125e+00, -1.1093e+00, 2.956e-01, 6.6376e-02),
    8: (-88.997, -2.2017e-01, 1.0748e+00, -2.9007e+00, 6.3265e+00, -8.263e+00, 5.5284e+00, -1.4761e+00),
    9: (-1.0, -1.4658e+00, 4e+00, -7.7043e+00, 1.0097e+01, -7.5769e+00, 2.9103e+00, -4.4606e-01),
    10: (-7.7593, -5.6243e-01, 5.8782e-01, -5.0757e-01, 3.8017e-01, -1.8299e-01, 4.7252e-02, -5.0317e-03),
    11: (-2.9132, -3.0873e-01, 2.3923e-01, -1.5123e-01, 6.7354e-02, -1.9512e-02, 3.2974e-03, -2.4471e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411134B1/embodiment-4")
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
