"""US10012819B2/embodiment-5: miniature camera lens, 6 elements, 6.764 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.764 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.192, None),  # 1: stop
    (4.563569603, 0.599, (1.545, 55.96)),
    (12.25975711, 0.0, None),
    (INF, 0.379, None),
    (-11.4051015, 0.698, (1.545, 55.96)),  # 5
    (-5.296657812, 0.1, None),
    (4.084917147, 0.3, (1.661, 20.36)),
    (3.364216759, 0.659, None),
    (8.069484558, 0.3, (1.545, 55.96)),
    (5.269532169, 0.738, None),  # 10
    (-10.02602814, 1.358, (1.545, 55.96)),
    (-2.461015297, 1.035, None),
    (4.362013692, 0.8, (1.584, 29.88)),
    (1.929169201, 0.814, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-11.35714, 8.583259e-03, -4.037188e-03, -6.006335e-04, 7.309197e-04, -3.88779e-04, 8.36714e-05, -6.195589e-06, 1.181646e-09),
    3: (0.0, -9.647051e-03, -3.338764e-03, 1.629445e-03, -1.257996e-03, 4.514157e-04, -7.043064e-05, 3.99804e-06, 0.0),
    5: (0.0, -2.384933e-03, -1.394472e-03, 1.565747e-03, -8.854429e-04, 3.790188e-04, -7.157923e-05, 4.461584e-06, 0.0),
    6: (0.0, -2.258703e-03, 2.876423e-03, -2.149101e-03, 1.085518e-03, -2.799176e-04, 3.590212e-05, -2.036143e-06, 0.0),
    7: (0.0, -2.073953e-02, 3.4829e-03, -2.88183e-03, 9.699382e-04, -1.979149e-04, 2.250345e-05, -1.001346e-06, 0.0),
    8: (-1.230752, -1.676912e-02, 3.760234e-03, -1.988553e-03, 5.569074e-04, -8.64524e-05, 7.53475e-06, -2.93724e-07, 0.0),
    9: (0.0, -4.111133e-02, 8.268784e-03, -2.055045e-03, 7.447835e-04, -1.576372e-04, 1.614625e-05, -6.430954e-07, 0.0),
    10: (0.0, -3.750596e-02, 5.33367e-03, -5.730144e-04, -7.666115e-05, 4.423017e-05, -7.089089e-06, 4.014305e-07, 0.0),
    11: (-64.51204, -5.239608e-03, 2.910082e-03, -1.450749e-03, 3.815372e-04, -7.041683e-05, 7.55808e-06, -3.586549e-07, 0.0),
    12: (-1.248757, 5.161204e-04, 1.976867e-03, -9.413901e-04, 2.255901e-04, -3.226192e-05, 2.40959e-06, -6.803605e-08, 0.0),
    13: (-36.30348, -1.264185e-02, 1.336308e-03, -1.867466e-04, 1.867901e-05, -1.043328e-06, 2.958877e-08, -3.318735e-10, 0.0),
    14: (-5.457139, -7.4168e-03, 6.376408e-04, -5.019509e-05, 2.690506e-06, -9.130968e-08, 1.736321e-09, -1.415863e-11, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012819B2/embodiment-5")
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
