"""US8743479B2/embodiment-8: miniature camera lens, 5 elements, 2.83 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.83 / 2.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.65304, 0.396, (1.544, 55.9)),  # 1
    (-6.7721, -0.013, None),
    (INF, 0.109, None),  # 3: stop
    (4.5548, 0.25, (1.64, 23.3)),
    (1.50153, 0.161, None),  # 5
    (-17.5439, 0.408, (1.535, 56.3)),
    (-1.38318, 0.261, None),
    (-0.77785, 0.324, (1.535, 56.3)),
    (-0.76723, 0.272, None),
    (3.3424, 0.531, (1.535, 56.3)),  # 10
    (0.95476, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.249, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.0950675, -2.36154e-02, -1.95897e-01, 5.32647e-01, -9.02546e-01, -4.63998e-01, -2.98896e-01, 0.0),
    2: (-1.0, -1.56969e-01, 5.16697e-01, -1.63173e+00, 7.07325e-01, -8.93676e-01, 3.27606e+00, 0.0),
    4: (3.0, -4.41319e-01, 1.2331e+00, -3.17359e+00, 2.19894e-01, 4.61646e+00, -2.79307e+00, 0.0),
    5: (-11.8964, -4.15652e-02, 3.78758e-01, -1.24774e+00, 2.73781e-01, -3.14558e-01, 2.50121e+00, 0.0),
    6: (-1.0, -2.59277e-01, 1.66107e-01, 1.33968e+00, -5.36153e-01, -1.57154e+00, 2.75117e+00, -1.52324e+00),
    7: (1.03421, 1.39113e-03, 4.80047e-02, 2.14466e-01, 1.36946e+00, -3.98031e-01, 1.63765e-01, 0.0),
    8: (-2.45094, 3.12296e-01, -5.79806e-01, 1.42047e+00, -1.4177e+00, 2.99715e-01, 4.99523e-01, -4.20386e-01),
    9: (-0.892107, 6.10495e-01, -3.9474e-01, 1.44164e-01, 2.27544e-01, -1.22175e-01, -1.38974e-01, 7.05271e-02),
    10: (-20.0, -2.50576e-01, 1.095e-01, -4.74917e-02, 9.82261e-03, 7.25932e-03, -2.03142e-04, -1.29984e-03),
    11: (-6.47853, -1.29471e-01, 6.28754e-02, -2.737e-02, 6.53944e-03, -1.05267e-03, 1.06963e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743479B2/embodiment-8")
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
