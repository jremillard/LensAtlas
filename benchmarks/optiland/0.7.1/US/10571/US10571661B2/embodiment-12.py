"""US10571661B2/embodiment-12: miniature camera lens, 8 elements, 5.15 mm, f/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.15 / 1.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.514, 0.313, (1.53, 55.8)),  # 1
    (3.413, 0.433, None),
    (INF, -0.325, None),  # 3: stop
    (3.43, 0.7, (1.535, 56.3)),
    (12.995, 0.066, None),  # 5
    (19.991, 0.23, (1.671, 19.5)),
    (5.985, 0.248, None),
    (2.866, 0.371, (1.544, 56)),
    (5.03, 0.036, None),
    (INF, 0.497, None),  # 10
    (129.455, 0.3, (1.66, 20.4)),
    (10.742, 0.087, None),
    (-5.811, 0.601, (1.544, 56)),
    (-1.981, 0.337, None),
    (-15.034, 0.53, (1.66, 20.4)),  # 15
    (-93.901, 0.36, None),
    (5.423, 0.655, (1.535, 56.3)),
    (1.664, 0.52, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.373, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.66633, 1.3027e-03, -1.1392e-02, 3.1017e-03, -5.655e-04, -7.7201e-05, 2.786e-05, 0.0, 0.0, 0.0),
    2: (-0.97125, 1.6921e-02, -4.8484e-02, 3.2988e-02, -9.8515e-03, 1.0727e-03, 0.0, 0.0, 0.0, 0.0),
    4: (2.0543, 1.4202e-02, -4.0109e-02, 2.9848e-02, -8.5209e-03, 7.341e-04, 0.0, 0.0, 0.0, 0.0),
    5: (53.216, -4.4904e-03, -1.5007e-02, 9.912e-04, 2.4335e-03, -6.0622e-04, 0.0, 0.0, 0.0, 0.0),
    6: (78.644, -2.9366e-02, 3.1071e-02, -2.7596e-02, 1.3292e-02, -2.4613e-03, 1.397e-04, 0.0, 0.0, 0.0),
    7: (-22.575, -4.2209e-02, 5.4053e-02, -3.7235e-02, 1.6315e-02, -3.4984e-03, 3.9498e-04, 0.0, 0.0, 0.0),
    8: (-11.432, 7.8521e-03, -9.7715e-03, -2.5535e-03, -6.7212e-04, 7.9918e-04, -4.374e-05, 0.0, 0.0, 0.0),
    9: (-5.557, -6.0229e-03, -1.2755e-02, 9.3099e-03, -1.151e-02, 4.9664e-03, -7.4607e-04, 0.0, 0.0, 0.0),
    11: (42.796, -1.1821e-01, 7.9211e-02, -8.3018e-02, 5.1991e-02, -1.8492e-02, 3.2017e-03, -1.8378e-04, 0.0, 0.0),
    12: (20.559, -1.6205e-01, 2.5311e-01, -3.228e-01, 2.1519e-01, -7.6447e-02, 1.3647e-02, -9.4854e-04, 0.0, 0.0),
    13: (9.351, -4.2753e-02, 2.2866e-01, -3.462e-01, 2.4711e-01, -9.2786e-02, 1.7678e-02, -1.3415e-03, 0.0, 0.0),
    14: (-0.87089, 9.4986e-02, -9.8505e-02, 5.4376e-02, -1.5946e-02, 1.638e-03, 2.1726e-04, -4.324e-05, 0.0, 0.0),
    15: (-82.435, 1.269e-01, -1.6808e-01, 1.1598e-01, -5.5977e-02, 1.7978e-02, -3.7392e-03, 4.5524e-04, -2.5336e-05, 0.0),
    16: (-90.0, 4.5484e-02, -5.2025e-02, 2.333e-02, -6.6821e-03, 1.142e-03, -1.0553e-04, 3.9941e-06, 0.0, 0.0),
    17: (-3.843, -1.9948e-01, 1.0579e-01, -5.0978e-02, 1.9608e-02, -5.1803e-03, 8.9321e-04, -9.604e-05, 5.8252e-06, -1.5148e-07),
    18: (-7.7071, -5.9989e-02, 2.1113e-02, -5.1986e-03, 7.9856e-04, -6.384e-05, 4.5237e-07, 3.5257e-07, -2.6434e-08, 6.2584e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-12")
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
