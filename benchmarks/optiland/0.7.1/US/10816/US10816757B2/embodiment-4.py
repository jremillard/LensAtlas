"""US10816757B2/embodiment-4: camera lens, 5 elements, 5.607 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.607 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.54684166, 3.462, (1.76181, 26.5988)),  # 1
    (3.365666076, 2.897, None),
    (4.540137658, 2.899, (1.788, 47.4726)),
    (-42.08400044, 0.205, None),
    (INF, 1.571, None),  # 5: stop
    (-2.716129422, 1.481, (1.5112, 56.8)),
    (-2.799480052, 0.2, None),
    (5.808840913, 3.523, (1.66672, 48.4005)),
    (-4.168999147, 0.001, None),
    (-4.168999147, 1.86, (1.92285, 18.8915)),  # 10
    (17.58035607, 0.401, None),
    (INF, 0.61, None),
    (INF, 0.889, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 4.782199e-04, 1.063728e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 6.522352e-04, 5.925744e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-2.09379, 1.517528e-02, -6.544566e-02, 7.18485e-02, -4.315758e-02, 1.414412e-02, -2.376358e-03, 1.587262e-04),
    7: (-1.2098885, 6.351218e-03, -5.690997e-03, 3.039744e-03, -9.817291e-04, 1.88715e-04, -1.935029e-05, 8.082645e-07),
    8: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10816757B2/embodiment-4")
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
