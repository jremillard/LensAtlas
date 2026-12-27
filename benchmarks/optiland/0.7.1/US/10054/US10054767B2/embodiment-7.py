"""US10054767B2/embodiment-7: miniature camera lens, 6 elements, 4.722 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.722 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.096, None),  # 1: stop
    (4.017674667, 0.684, (1.544, 55.96)),
    (105.0134021, 0.0, None),
    (INF, 0.075, None),
    (5.154186129, 0.325, (1.584, 29.88)),  # 5
    (3.055110739, 0.383, None),
    (3.394319238, 0.325, (1.642, 22.46)),
    (2.447998808, 0.178, None),
    (4.645521898, 0.9, (1.544, 55.96)),
    (-5.169619101, 0.526, None),  # 10
    (-1.497430088, 0.8, (1.544, 55.96)),
    (-1.310743543, 0.05, None),
    (2.646738083, 0.987, (1.642, 22.46)),
    (1.496470015, 0.718, None),
    (INF, 0.269, (1.517, 64.13)),  # 15
    (INF, 1.081, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-77.69994, 1.342682e-01, -2.484947e-01, 3.365242e-01, -3.113953e-01, 1.771036e-01, -5.573642e-02, 7.366575e-03, 1.112092e-01),
    3: (-22.87814, -1.980568e-02, -8.287559e-02, 1.413447e-01, -1.235782e-01, 6.20271e-02, -1.736428e-02, 2.09539e-03, 0.0),
    5: (-89.99338, 7.223733e-02, -2.143573e-01, 2.688429e-01, -1.909993e-01, 7.839576e-02, -1.751426e-02, 1.650571e-03, 0.0),
    6: (-33.57762, 1.34391e-01, -2.198588e-01, 2.191102e-01, -1.385503e-01, 5.212437e-02, -1.09753e-02, 9.886715e-04, 0.0),
    7: (0.3733783, -7.350535e-02, 2.770471e-02, -5.363556e-02, 5.168318e-02, -2.568195e-02, 6.071212e-03, -5.3315e-04, 0.0),
    8: (-1.440074, -7.575536e-02, 3.428303e-02, -3.520011e-02, 2.442048e-02, -9.75591e-03, 2.036429e-03, -1.685336e-04, 0.0),
    9: (-1.966488, -1.623838e-02, 1.748199e-02, -1.378722e-02, 6.358563e-03, -1.797669e-03, 2.524793e-04, -1.383999e-05, 0.0),
    10: (3.888052, -2.470081e-02, 2.378759e-02, -1.537821e-02, 7.608495e-03, -1.983705e-03, 2.357026e-04, -9.080767e-06, 0.0),
    11: (-1.700265, -1.5002e-02, 1.333168e-02, -1.324404e-02, 9.989938e-03, -3.081518e-03, 4.244035e-04, -2.218635e-05, 0.0),
    12: (-4.270645, -1.189252e-01, 8.568416e-02, -4.476646e-02, 1.583555e-02, -3.183602e-03, 3.292609e-04, -1.377558e-05, 0.0),
    13: (-0.8903394, -4.478355e-02, 7.89664e-03, -1.845727e-03, 3.06758e-04, -2.894905e-05, 1.143121e-06, -1.525635e-09, 0.0),
    14: (-4.942191, -8.591029e-03, 8.209777e-05, 2.894899e-05, -3.233196e-06, 2.305132e-07, -2.332634e-08, 1.201183e-09, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10054767B2/embodiment-7")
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
