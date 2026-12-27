"""US9851534B2/embodiment-2: miniature camera lens, 5 elements, 1.933 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.933 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.017633, None),  # 1: stop
    (6.34633, 0.624774, (1.565, 58)),
    (-1.336, 0.360605, None),
    (-0.52157, 0.302683, (1.65, 21.4)),
    (-0.74004, 0.05, None),  # 5
    (2.07971, 0.6, (1.565, 58)),
    (-5.87484, 0.082571, None),
    (-1.96145, 0.300517, (1.65, 21.4)),
    (-1.27516, 0.281239, None),
    (-1.23794, 0.208473, (1.65, 21.4)),  # 10
    (-4.09489, 0.1, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.399999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (45.031907, -2.52361e-01, -2.84452e-03, -8.54592e-01, -6.92339e-01, 5.73209e+00, -1.20415e+01),
    3: (0.356363, -1.33782e-01, -2.50516e-01, 6.3819e-01, -6.62762e-01, -3.84009e-01, 1.02173e-01),
    4: (-1.43439, 3.01814e-02, 5.25e-02, 9.20756e-01, -1.0212e+00, -2.55516e+00, 2.81468e+00),
    5: (-0.58633, 1.35453e-01, 5.03572e-01, -9.15919e-02, -3.94943e-01, -3.07033e-03, 1.74595e-01),
    6: (-49.844293, -8.9473e-02, -7.71751e-02, 2.0534e-02, 2.17466e-02, 2.50633e-02, -1.30316e-02),
    7: (20.2538, -1.51946e-01, 1.33241e-02, 1.40042e-02, -1.95596e-02, 8.57798e-03, 6.3022e-03),
    8: (0.954593, 1.11864e-01, -5.4367e-02, 3.51006e-02, 8.13004e-03, -8.69568e-03, -2.59224e-03),
    9: (-0.707723, 8.78621e-03, 3.15861e-02, 6.13972e-03, 3.02339e-03, 2.15703e-03, -1.06288e-03),
    10: (-0.370411, 1.04771e-03, 3.61403e-02, 2.06494e-02, 2.03916e-03, -1.15268e-03, -6.38058e-04),
    11: (-50.0, 5.69996e-03, 1.14704e-02, -6.39985e-03, 8.52755e-04, 1.74399e-04, -6.57554e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9851534B2/embodiment-2")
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
