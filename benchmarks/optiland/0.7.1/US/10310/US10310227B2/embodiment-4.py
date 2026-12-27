"""US10310227B2/embodiment-4: miniature camera lens, 7 elements, 3.91 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.48, None),  # 1: stop
    (2.112, 0.583, (1.534, 55.9)),
    (10.002, 0.05, None),
    (2.287, 0.2, (1.671, 19.3)),
    (1.452, 0.21, None),  # 5
    (3.157, 0.599, (1.559, 40.4)),
    (-32.834, -0.015, None),
    (INF, 0.286, None),
    (-122.839, 0.257, (1.634, 23.8)),
    (-50.417, 0.327, None),  # 10
    (-16.808, 0.685, (1.534, 55.9)),
    (-2.101, 0.035, None),
    (-33.626, 0.296, (1.66, 20.4)),
    (11.19, 0.656, None),
    (-6.11, 0.2, (1.534, 55.9)),  # 15
    (2.067, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.265, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.37763, -2.534e-03, 3.6742e-02, -7.6956e-02, 9.055e-02, -5.98e-02, 2.1121e-02, -3.059e-03, 0.0, 0.0),
    3: (-5.511, 7.6871e-03, 9.5136e-02, -2.3206e-01, 2.9296e-01, -2.1025e-01, 8.2506e-02, -1.3823e-02, 0.0, 0.0),
    4: (-0.41219, -1.5424e-01, 2.4293e-01, -4.3265e-01, 4.8652e-01, -3.2724e-01, 1.2119e-01, -1.9271e-02, 0.0, 0.0),
    5: (-0.6, -1.6548e-01, 1.9826e-01, -2.8199e-01, 2.7837e-01, -1.7472e-01, 6.2827e-02, -1.0048e-02, 0.0, 0.0),
    6: (-6.6975, 2.3682e-02, 6.6881e-02, -1.4905e-01, 2.053e-01, -1.6735e-01, 7.4315e-02, -1.3743e-02, 0.0, 0.0),
    7: (-57.411, -4.2734e-02, -4.0771e-04, 1.4678e-02, -1.3192e-02, -1.0195e-03, 7.2571e-03, -2.8515e-03, 0.0, 0.0),
    9: (-6.0793, -1.6317e-01, 3.0305e-02, -7.7842e-02, 1.0999e-01, -6.6574e-02, 1.7393e-02, -1.2172e-03, 0.0, 0.0),
    10: (-0.00000000086679, -1.3454e-01, -2.6405e-02, 5.9541e-02, -1.1223e-01, 1.6764e-01, -1.3323e-01, 5.2472e-02, -8.1428e-03, 0.0),
    11: (-46.232, -3.9448e-02, 1.8391e-01, -7.8957e-01, 1.6291e+00, -2.1482e+00, 1.8432e+00, -9.9772e-01, 3.0952e-01, -4.2382e-02),
    12: (-10.249, 6.2631e-02, -3.1111e-01, 4.911e-01, -6.4627e-01, 6.754e-01, -4.9233e-01, 2.2199e-01, -5.4824e-02, 5.6208e-03),
    13: (-36.614, 8.7782e-02, -3.9141e-01, 4.5546e-01, -4.9653e-01, 5.3443e-01, -4.1162e-01, 1.8766e-01, -4.5125e-02, 4.4068e-03),
    14: (-5.5111, -2.01e-02, -6.4115e-02, -5.0287e-02, 1.4763e-01, -1.2296e-01, 5.3714e-02, -1.3272e-02, 1.7537e-03, -9.6247e-05),
    15: (-89.979, -3.7075e-01, 3.7699e-01, -3.7385e-01, 2.5574e-01, -1.0888e-01, 2.8759e-02, -4.6619e-03, 4.3677e-04, -1.8688e-05),
    16: (-19.377, -1.2272e-01, 8.1707e-02, -4.8625e-02, 2.2014e-02, -6.9698e-03, 1.4615e-03, -1.9262e-04, 1.4386e-05, -4.6183e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310227B2/embodiment-4")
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
