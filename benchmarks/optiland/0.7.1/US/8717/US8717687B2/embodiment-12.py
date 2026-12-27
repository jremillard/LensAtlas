"""US8717687B2/embodiment-12: miniature camera lens, 5 elements, 3.65 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.204, None),  # 1: stop
    (1.74436, 0.488, (1.544, 55.9)),
    (100.0, 0.088, None),
    (INF, 0.028, None),
    (6.4634, 0.25, (1.634, 23.8)),  # 5
    (2.05259, 0.377, None),
    (4.3745, 0.507, (1.544, 55.9)),
    (14.9033, 0.509, None),
    (-16.4609, 0.697, (1.544, 55.9)),
    (-0.76302, 0.124, None),  # 10
    (-3.2917, 0.32, (1.535, 56.3)),
    (0.86748, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.750319, -2.47056e-02, 1.30719e-02, -8.92744e-02, 9.63043e-02, -4.15706e-02, -3.52843e-02),
    3: (-1.0, -3.83499e-02, 9.28313e-02, -1.04061e-01, -1.52804e-01, 3.03426e-01, -1.76062e-01),
    5: (0.0928883, -1.41993e-01, 3.53848e-01, -4.53164e-01, 1.31614e-01, 1.84925e-01, -1.21399e-01),
    6: (1.07443, -1.52433e-01, 2.99523e-01, -2.9697e-01, 6.19993e-02, 1.2015e-01, -6.53581e-02),
    7: (-88.0846, -3.16043e-03, -9.23904e-02, 4.68151e-02, 5.1977e-02, -9.3479e-02, 3.59738e-02),
    8: (-1.0, -1.19025e-01, 8.43335e-02, -1.8044e-01, 1.55508e-01, -7.19459e-02, 1.24961e-02),
    9: (-1.0, -9.514e-02, 1.36125e-01, -1.43875e-01, 7.6064e-02, -2.66438e-02, 4.01959e-03),
    10: (-4.32106, -8.62573e-02, 8.12196e-02, -3.23427e-02, 7.90923e-03, -1.04248e-03, 5.57297e-05),
    11: (-62.3005, -1.04548e-01, 4.04467e-03, 1.80733e-02, -5.81051e-03, 7.04785e-04, -2.99369e-05),
    12: (-7.1253, -9.17438e-02, 3.38576e-02, -9.47795e-03, 1.56106e-03, -1.40695e-04, 5.16127e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-12")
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
