"""US10209489B2/example-2: miniature camera lens, 6 elements, 5.45 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.45 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.966, 0.49, (1.5348, 55.7)),  # 1: stop
    (-76.673, 0.072, None),
    (5.554, 0.245, (1.6422, 22.4)),
    (2.186, 0.499, None),
    (19.784, 0.757, (1.5348, 55.7)),  # 5
    (-13.425, 0.362, None),
    (57.999, 0.485, (1.5348, 55.7)),
    (-2.392, 0.515, None),
    (-2.228, 0.824, (1.5348, 55.7)),
    (-19.29, 0.303, None),  # 10
    (-2.501, 0.6, (1.5348, 55.7)),
    (-54.473, 0.1, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.541, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 6.809e-03, 6.934e-03, 8.236e-04, 1.166e-02, -9.922e-04, -1.321e-04, -8.559e-03),
    2: (0.0, -5.732e-02, 2.081e-01, -3.609e-01, 3.959e-01, -2.685e-01, 9.526e-02, -3.876e-02),
    3: (0.0, -1.603e-01, 3.151e-01, -4.628e-01, 3.684e-01, -1.572e-01, 2.713e-02, -3.508e-02),
    4: (0.0, -1.047e-01, 1.495e-01, -1.112e-01, 1.755e-02, 6.154e-02, -5.294e-02, 1.079e-02),
    5: (0.0, -4.861e-02, -8.192e-04, -2.736e-02, 4.827e-02, -4.508e-02, 2.459e-02, -4.701e-03),
    6: (0.0, -1.254e-01, 1.722e-02, -5.15e-02, -7.986e-03, 6.464e-02, -4.465e-02, 9.382e-03),
    7: (0.0, -7.612e-02, 1.089e-01, -1.806e-01, 1.191e-01, -3.306e-02, -9.963e-05, 8.961e-04),
    8: (0.0, 2.051e-02, 7.945e-02, -4.369e-02, 1.408e-02, -4.783e-03, 7.967e-04, 7.706e-06),
    9: (0.0, -7.66e-02, 1.093e-01, -5.506e-02, 1.191e-02, 4.317e-04, -8.955e-04, 1.681e-04),
    10: (0.0, -1.362e-01, 8.733e-02, -2.609e-02, 2.7e-03, 4.029e-04, -1.214e-04, 8.175e-06),
    11: (0.0, -5.338e-02, 3.911e-02, -7.816e-03, 7.54e-04, -3.865e-06, -5.268e-06, 2.073e-07),
    12: (0.0, 4.832e-03, -5.184e-03, 8.132e-04, -2.51e-05, -3.442e-06, 2.691e-07, -1.127e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209489B2/example-2")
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
