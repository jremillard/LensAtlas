"""US9625680B2/embodiment-3: miniature camera lens, 5 elements, 2.88 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.201, 0.24, (1.53, 55.8)),  # 1
    (1.342, 0.15, None),
    (INF, -0.054, None),  # 3: stop
    (2.306, 0.462, (1.544, 55.9)),
    (-1.6, 0.03, None),  # 5
    (17.328, 0.24, (1.639, 23.5)),
    (1.844, 0.449, None),
    (-1.081, 0.4, (1.639, 23.5)),
    (-1.379, 0.03, None),
    (1.502, 0.759, (1.544, 55.9)),  # 10
    (1.315, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.5931, 2.4356e-02, 7.7468e-02, -1.4238e+00, 1.967e+00, -1.9555e+00, 0.0, 0.0),
    2: (-3.1893, 8.3715e-03, -3.8261e-02, -1.1011e+00, 7.6918e-01, -5.8373e-01, 0.0, 0.0),
    4: (-25.532, 1.7228e-01, -2.118e-01, -1.1853e-01, 5.1099e-01, 4.8181e-01, -8.9488e-01, 0.0),
    5: (-5.0474, 4.3431e-01, -5.5181e+00, 3.04e+01, -1.0474e+02, 2.2714e+02, -2.7473e+02, 1.3848e+02),
    6: (-90.0, 4.0162e-01, -4.5272e+00, 1.9235e+01, -4.7427e+01, 6.6729e+01, -4.214e+01, 0.0),
    7: (-7.0093, 1.4677e-01, -1.0666e+00, 2.6429e+00, -4.4116e+00, 4.971e+00, -3.3978e+00, 0.0),
    8: (-12.51, -3.7874e-01, 2.006e+00, -9.7401e+00, 2.5897e+01, -3.9505e+01, 2.6227e+01, -3.8682e+00),
    9: (-6.4835, -4.0073e-02, -2.0427e-01, -5.3783e-01, 3.7583e+00, -7.0984e+00, 5.5516e+00, -1.514e+00),
    10: (-11.008, -4.0778e-02, -6.5872e-01, 1.4767e+00, -1.582e+00, 8.9912e-01, -2.5894e-01, 2.9848e-02),
    11: (-3.7894, -1.6749e-01, 5.9897e-02, 5.5375e-03, -1.8117e-02, 7.4703e-03, -1.3327e-03, 8.9883e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625680B2/embodiment-3")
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
