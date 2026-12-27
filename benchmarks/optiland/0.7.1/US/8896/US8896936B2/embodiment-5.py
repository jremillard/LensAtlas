"""US8896936B2/embodiment-5: miniature camera lens, 5 elements, 3.49 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.49 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.305, 0.541, (1.544, 55.9)),
    (-17.361, 0.177, None),
    (-3.01, 0.435, (1.65, 21.4)),
    (19.724, 0.322, None),  # 5
    (-37.222, 0.768, (1.544, 55.9)),
    (-1.317, 0.457, None),
    (-0.395, 0.25, (1.544, 55.9)),
    (-0.696, 0.045, None),
    (-18.4, 0.38, (1.544, 55.9)),  # 10
    (-4.582, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.082923, -2.0483e-02, -1.3921e-02, -6.4883e-02, -2.6477e-01, -1.0428e-01, 0.0, 0.0),
    3: (0.0, -1.0089e-01, -2.1094e-01, 5.0853e-02, -2.3386e-01, 1.138e-02, 0.0, 0.0),
    4: (-1.0, -5.8543e-02, -1.0198e-02, -1.0093e-01, 2.7512e-01, 3.0391e-02, 0.0, 0.0),
    5: (-1.0, 3.4329e-02, 1.7311e-01, -2.6439e-01, 3.7295e-01, 9.6936e-02, 0.0, 0.0),
    6: (-1.3815, -1.4689e-01, -5.9679e-02, -2.5169e-01, 2.937e-01, -1.2824e-01, -1.4277e-01, -2.8356e-01),
    7: (-0.067229, -7.0354e-02, -1.0453e-01, 5.8268e-02, 5.8368e-02, -3.8463e-02, 0.0, 0.0),
    8: (-1.136, 2.6405e-01, -5.6844e-02, -1.3166e-02, 1.2988e-02, 3.4133e-03, 0.0, 0.0),
    9: (-1.2115, 1.9681e-01, -6.9403e-03, -2.5547e-02, -2.9189e-03, 3.1107e-03, 0.0, 0.0),
    10: (0.0, -5.3221e-02, -2.8678e-02, 2.1402e-04, 2.2242e-03, -4.8446e-05, 5.9645e-06, 0.0),
    11: (-85.0, 2.2736e-02, -3.1351e-02, 6.1737e-04, 5.9268e-04, -4.7831e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8896936B2/embodiment-5")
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
