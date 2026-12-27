"""US9341820B2/embodiment-8: miniature camera lens, 5 elements, 7.22 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.22 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.029, None),  # 1: stop
    (4.493, 2.013, (1.542, 62.9)),
    (-20.23, 0.488, None),
    (-2.882, 0.35, (1.633, 23.4)),
    (7.207, 0.266, None),  # 5
    (2.474, 0.47, (1.633, 23.4)),
    (5.143, 0.1, None),
    (2.355, 1.717, (1.544, 55.9)),
    (8.498, 0.902, None),
    (2.841, 0.45, (1.53, 55.8)),  # 10
    (1.881, 1.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.98, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5623, -7.7674e-04, -5.3943e-04, 8.7492e-05, -7.3206e-05, 1.6833e-05, -1.6919e-06, 0.0),
    3: (-50.0, 2.3984e-03, -5.4201e-03, 4.726e-04, 3.1413e-05, -5.711e-06, 8.1852e-08, 0.0),
    4: (-9.9074, -1.1075e-03, -8.2465e-03, 2.6725e-03, -5.429e-04, 6.9822e-05, -4.352e-06, 9.0134e-08),
    5: (-50.0, -3.4368e-02, 5.1342e-03, -6.065e-04, 9.6271e-06, 5.114e-06, 3.7827e-08, -3.2457e-08),
    6: (-0.62393, -5.2452e-02, 8.8352e-03, -1.2967e-03, 3.2135e-05, 1.036e-05, 1.3164e-06, -2.3721e-07),
    7: (0.0, -1.5838e-02, 5.9195e-03, -2.6842e-03, 6.9903e-04, -9.7991e-05, 8.8325e-06, -4.4819e-07),
    8: (-6.961, 1.6857e-02, 3.151e-03, -3.2384e-03, 1.0449e-03, -1.8259e-04, 1.8511e-05, -8.1896e-07),
    9: (-19.061, -3.0451e-04, 9.1536e-03, -4.8569e-03, 1.2483e-03, -1.8688e-04, 1.2072e-05, 6.226e-07),
    10: (-11.974, -5.5201e-02, -5.3646e-03, 7.8388e-03, -2.819e-03, 3.1394e-04, 2.8123e-05, -5.73e-06),
    11: (-4.795, -4.6313e-02, 4.7433e-03, 2.6306e-03, -1.5281e-03, 3.558e-04, -3.9329e-05, 1.6731e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341820B2/embodiment-8")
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
