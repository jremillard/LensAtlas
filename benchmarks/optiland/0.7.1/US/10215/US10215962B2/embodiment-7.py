"""US10215962B2/embodiment-7: miniature camera lens, 7 elements, 0.65 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.65 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.82, 0.604, (1.545, 56.1)),  # 1
    (0.855, 2.294, None),
    (-12.89, 1.226, (1.66, 20.4)),
    (-2.906, 0.333, None),
    (-1.753, 1.5, (1.639, 23.5)),  # 5
    (-1.354, 0.315, None),
    (INF, 0.05, None),  # 7: stop
    (10.281, 1.072, (1.544, 56)),
    (-0.979, 0.032, (1.485, 53.2)),
    (-0.875, 0.5, (1.66, 20.4)),  # 10
    (-35.47, 0.087, None),
    (2.619, 1.182, (1.534, 55.9)),
    (-1.9, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.292, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1316, -5.8124e-03, 3.3906e-04, -8.3241e-06, 7.8629e-08, 0.0, 0.0, 0.0),
    2: (-1.0085, 5.1329e-02, 3.224e-03, -1.3038e-03, 0.0, 0.0, 0.0, 0.0),
    3: (54.835, -4.037e-02, -5.342e-03, -6.9361e-03, 8.1489e-03, -1.5071e-03, -5.2374e-06, 0.0),
    4: (-0.18918, 4.4426e-02, -4.5031e-02, 7.1415e-02, -4.5405e-02, 1.4756e-02, -7.1921e-04, 0.0),
    5: (-7.8496, -4.9244e-02, 7.4166e-02, -5.8039e-02, 2.3425e-02, -9.13e-03, 0.0, 0.0),
    6: (-5.9871, -8.4408e-02, 8.457e-02, -9.8428e-02, 5.6885e-02, -1.3259e-02, 0.0, 0.0),
    8: (-46.635, 2.5004e-01, -3.6939e-01, 4.4036e-01, -2.2663e-01, -5.3587e-02, 0.0, 0.0),
    9: (-0.19802, -3.3524e-01, -1.0698e+00, 7.2658e+00, -1.524e+01, 1.8121e+01, -9.5885e+00, 0.0),
    10: (-0.90839, -4.9383e-02, -5.1689e-02, 1.669e-01, -1.9815e-01, 7.7681e-02, -1.2843e-02, 0.0),
    11: (-85.547, 1.16e-01, -1.9093e-01, 1.1376e-01, -4.731e-02, 1.6454e-02, -2.6557e-03, 1.8197e-04),
    12: (-3.7914, 6.6103e-02, -2.0784e-01, 2.7584e-01, -2.675e-01, 1.6331e-01, -5.5997e-02, 8.2917e-03),
    13: (-1.6682, 9.6761e-03, -5.1272e-02, 7.906e-02, -7.8897e-02, 4.5156e-02, -1.4059e-02, 1.8985e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215962B2/embodiment-7")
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
