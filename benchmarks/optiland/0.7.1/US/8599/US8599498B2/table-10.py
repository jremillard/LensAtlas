"""US8599498B2/table-10: miniature camera lens, 5 elements, 4.95 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.95 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.250868, 0.765, (1.535, 56.3)),  # 1
    (-89.689579, 0.07, None),
    (1.623401, 0.32, (1.633, 23.4)),
    (0.893401, 0.343, None),
    (INF, 0.07, None),  # 5: stop
    (28.839773, 1.001, (1.535, 56.3)),
    (-1.876143, 0.475, None),
    (4.526045, 0.372, (1.633, 23.4)),
    (4.520967, 0.742, None),
    (-2.144538, 0.823, (1.535, 56.3)),  # 10
    (-17.220438, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.509207, -7.15633e-03, -7.05949e-03, 1.69791e-03, 2.00151e-04, -2.43556e-04, 0.0, 0.0),
    2: (-20.0, 8.50369e-04, 6.43076e-03, -7.49825e-03, 2.17364e-03, -2.98561e-04, 0.0, 0.0),
    3: (-0.223879, -7.49518e-02, 6.4849e-02, -4.30727e-02, 7.58558e-03, -8.25671e-03, 0.0, 0.0),
    4: (-0.0060999, -1.5276e-01, 2.41036e-02, 1.34888e-02, -1.58333e-01, 8.10358e-02, 0.0, 0.0),
    6: (20.0, -7.48082e-03, -2.19696e-01, 9.10733e-01, -1.90132e+00, 1.53268e+00, 0.0, 0.0),
    7: (-1.30817, -1.52908e-01, -2.15067e-02, 7.12924e-02, -1.21223e-01, 3.20878e-02, 0.0, 0.0),
    8: (-58.881, -1.01018e-01, -6.24868e-02, 7.92817e-02, -1.92772e-02, -1.68013e-02, 6.77767e-03, 0.0),
    9: (3.49962, -9.97947e-02, -3.05221e-02, 7.18229e-02, -4.41271e-02, 1.24205e-02, -1.34646e-03, 0.0),
    10: (0.146211, -1.3282e-02, -8.20658e-03, 7.79055e-03, -1.37644e-03, 1.4252e-04, 5.32309e-05, 7.98565e-06),
    11: (9.94439, -5.07063e-02, 3.33832e-03, -8.34969e-04, 2.69938e-04, -3.75421e-05, -1.21513e-05, 3.05664e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8599498B2/table-10")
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
