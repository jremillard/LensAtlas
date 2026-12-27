"""US11391919B2/embodiment-7: telephoto lens, 6 elements, 17.07 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 17.07 / 3.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.148, None),  # 1
    (3.568, 2.455, (1.534, 55.9)),
    (-21.803, 0.035, None),
    (-19.944, 0.286, (1.584, 28.2)),
    (62.952, 0.375, None),  # 5
    (-37.359, 0.468, (1.587, 26.6)),
    (3.212, 0.326, None),
    (INF, 0.035, None),  # 8: stop
    (4.414, 0.916, (1.534, 55.9)),
    (100.0, 0.612, None),  # 10
    (-8.551, 0.342, (1.614, 26)),
    (7.028, 0.176, None),
    (INF, -0.126, None),
    (5.435, 0.549, (1.72, 13.5)),
    (28.324, 1.0, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 7.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.55585, 1.1585e-03, 6.5827e-05, 9.2259e-06, -1.4932e-06, 5.01e-07, -7.1509e-08, 4.7204e-09),
    3: (-72.734, 7.7434e-04, -8.0715e-04, 5.3698e-04, -2.4816e-05, -3.9739e-05, 1.0231e-05, -7.4965e-07),
    4: (66.435, 3.719e-02, -2.1044e-02, 7.0051e-03, -1.2804e-03, 9.8882e-05, 3.7426e-06, -7.184e-07),
    5: (12.86, 4.5654e-02, -3.1239e-02, 8.9255e-03, -1.1605e-03, -4.0804e-05, 3.1367e-05, -2.628e-06),
    6: (-99.0, -4.1259e-02, 1.1058e-02, 3.36e-05, -9.9411e-04, 3.0432e-04, -3.8381e-05, 1.7618e-06),
    7: (-6.0025, -5.3606e-02, 3.6191e-02, -1.3104e-02, 2.5951e-03, -2.1911e-04, 7.8396e-06, 0.0),
    9: (-13.869, 1.9912e-02, 5.1141e-03, -6.0399e-03, 1.189e-03, 1.7776e-05, 0.0, 0.0),
    10: (90.0, 3.0326e-02, -5.1505e-03, -7.8238e-03, 2.6545e-03, -2.0767e-04, 0.0, 0.0),
    11: (-73.678, 1.6225e-02, -5.5938e-02, 2.1173e-02, -6.8933e-03, 2.1903e-03, -3.3014e-04, 0.0),
    12: (9.91, 1.2918e-02, -4.7796e-02, 2.282e-02, -5.3929e-03, 7.6016e-04, -6.3848e-05, 0.0),
    14: (-20.266, -9.0917e-03, 7.505e-03, -2.4412e-04, -7.7925e-04, 2.9432e-04, -3.5838e-05, 0.0),
    15: (-99.0, -1.6999e-02, 8.9101e-03, -1.3977e-03, 4.8306e-04, -3.5155e-04, 1.1776e-04, -1.36e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391919B2/embodiment-7")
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
