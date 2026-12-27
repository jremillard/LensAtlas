"""US8605367B2/table-19: miniature camera lens, 5 elements, 1.76 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.76 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (0.86989, 0.311, (1.544, 55.9)),
    (-3.4126, 0.059, None),
    (-9.3526, 0.2, (1.64, 23.3)),
    (1.7121, 0.141, None),  # 5
    (-41.6667, 0.187, (1.544, 55.9)),
    (12.3305, 0.074, None),
    (-2.55639, 0.329, (1.544, 55.9)),
    (-0.48484, 0.06, None),
    (4.0749, 0.278, (1.544, 55.9)),  # 10
    (0.46686, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.17, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.00312, 5.04694e-02, -1.47563e+00, 3.61075e+00, -9.52596e+01, -2.53399e+00, 0.0, 0.0),
    3: (1.0, -7.83657e-01, -6.67662e+00, 2.21194e+01, -9.31417e+01, 1.56329e+02, 0.0, 0.0),
    4: (-90.0, -9.944e-01, -4.50974e+00, 6.21491e+00, 8.76492e+01, 4.80669e+00, 0.0, 0.0),
    5: (-0.876894, -2.41953e-01, -2.44557e+00, 1.18302e+01, -2.02956e+01, 4.78919e+01, 0.0, 0.0),
    6: (-1.0, -7.09183e-01, -1.39407e+00, 3.74196e+00, -7.21243e-02, -1.56873e+01, 0.0, 0.0),
    7: (-90.0, -5.96689e-01, -4.43403e-01, 3.18168e-02, 4.65925e+00, 1.37225e+01, 0.0, 0.0),
    8: (17.3656, 2.67158e-01, -3.37294e-01, 4.22825e+01, -3.9062e+02, 1.70267e+03, -3.78233e+03, 3.36748e+03),
    9: (-3.14363, -3.54725e-01, 1.28266e+00, 1.82868e+01, -4.66196e+01, -3.13327e+01, 1.78353e+02, -1.35781e+02),
    10: (-2.85373, -1.98111e+00, 7.66479e+00, -1.80181e+01, 2.80639e+01, -2.74674e+01, 1.54081e+01, -3.97282e+00),
    11: (-5.18381, -1.20316e+00, 3.71005e+00, -8.4588e+00, 1.27451e+01, -1.21383e+01, 6.49354e+00, -1.47303e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605367B2/table-19")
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
