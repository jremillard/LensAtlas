"""US10302916B2/embodiment-10: miniature camera lens, 4 elements, 3.12 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.12 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.292, 0.58, (1.647, 19.5)),  # 1
    (10.549, -0.057, None),
    (INF, 0.554, None),  # 3: stop
    (3.197, 0.334, (1.647, 19.5)),
    (5.153, 0.682, None),  # 5
    (-0.855, 0.471, (1.619, 23.5)),
    (-1.071, -0.687, None),
    (INF, 0.722, None),
    (1.24, 0.824, (1.548, 40.4)),
    (1.588, 1.0, None),  # 10
    (INF, 0.3, (1.51, 64.2)),
    (INF, 0.277, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.549, 1.9563e-02, -4.6717e-02, 4.8715e-03, 9.0434e-03, -8.0448e-03, 6.2082e-09, 0.0),
    2: (-90.0, -5.3387e-02, -4.2089e-02, 2.1515e-02, -9.9953e-03, 1.8719e-03, 4.0106e-09, 0.0),
    4: (-32.401, 9.0776e-02, -3.0451e-01, 3.3248e-01, -3.002e-01, 1.3858e-01, -2.3585e-02, 0.0),
    5: (-90.0, 1.064e-01, -2.1031e-01, 9.1593e-02, 5.3401e-02, -1.0949e-01, 5.6274e-02, -9.2999e-03),
    6: (-0.79085, 4.7212e-01, -7.2837e-01, 6.7907e-01, -3.2087e-01, 8.5288e-02, -1.0796e-02, 2.4296e-04),
    7: (-0.59791, 1.3608e-01, -3.2491e-01, 5.4837e-01, -5.629e-01, 3.3845e-01, -1.006e-01, 1.1527e-02),
    9: (-2.4228, -1.2605e-01, 8.7874e-02, -3.4392e-02, 5.7519e-03, 2.6457e-04, -2.2098e-04, 2.0486e-05),
    10: (-0.80848, -1.527e-01, 6.8535e-02, -2.639e-02, 6.4325e-03, -9.6005e-04, 7.9065e-05, -2.8733e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302916B2/embodiment-10")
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
