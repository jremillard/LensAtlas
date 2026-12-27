"""US11156803B2/embodiment-4: miniature camera lens, 6 elements, 4.58 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 4.58 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.426, None),  # 1: stop
    (1.71, 0.58, (1.545, 56.1)),
    (7.546, 0.134, None),
    (7.335, 0.24, (1.669, 19.4)),
    (3.2, 0.277, None),  # 5
    (INF, 0.095, None),
    (27.338, 0.493, (1.584, 28.2)),
    (10.588, 0.126, None),
    (2.372, 0.305, (1.614, 26)),
    (2.79, 0.479, None),  # 10
    (5.173, 0.438, (1.544, 56)),
    (-6.992, 0.964, None),
    (-2.395, 0.392, (1.534, 55.9)),
    (5.962, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.1002, 5.2181e-02, -6.9814e-03, 2.3661e-02, -3.6925e-02, 2.9084e-02, -8.8455e-03, 0.0, 0.0, 0.0),
    3: (29.481, -5.2809e-02, 4.2845e-02, -1.8975e-02, -3.6842e-03, 9.298e-03, -5.019e-03, 0.0, 0.0, 0.0),
    4: (-9.4135, -6.9297e-02, 1.2099e-01, -4.8387e-02, -2.394e-02, 3.4541e-02, -1.2063e-02, 0.0, 0.0, 0.0),
    5: (3.3441, -3.9693e-02, 9.6638e-02, 2.827e-03, -9.675e-02, 1.0141e-01, -3.2992e-02, 0.0, 0.0, 0.0),
    7: (46.537, -4.5272e-02, 4.4151e-02, -1.1246e-01, 1.4827e-01, -1.067e-01, 2.903e-02, 0.0, 0.0, 0.0),
    8: (0.0, -2.4451e-01, 3.629e-01, -4.3868e-01, 2.6143e-01, -5.8844e-02, -1.5203e-02, 7.163e-03, 0.0, 0.0),
    9: (1.5808, -4.0316e-01, 5.1314e-01, -5.8167e-01, 4.5812e-01, -2.6789e-01, 1.0281e-01, -2.3635e-02, 2.5074e-03, 0.0),
    10: (-6.7991, -2.0996e-01, 2.2954e-01, -1.7488e-01, 9.9701e-02, -4.6564e-02, 1.5938e-02, -3.1673e-03, 2.6116e-04, 0.0),
    11: (-1.0611, -2.4835e-02, -7.2103e-02, 1.245e-01, -1.1286e-01, 6.3336e-02, -2.3047e-02, 5.1865e-03, -6.417e-04, 3.2953e-05),
    12: (-23.618, 2.8139e-02, -5.8743e-02, 6.2806e-02, -3.29e-02, 8.6958e-03, -1.0275e-03, -4.6689e-06, 1.2609e-05, -8.5189e-07),
    13: (-0.87568, -7.9803e-02, 2.9932e-02, 3.9126e-03, -4.0738e-03, 1.0592e-03, -1.4872e-04, 1.2263e-05, -5.6107e-07, 1.103e-08),
    14: (-90.0, -5.8665e-02, 2.0737e-02, -5.7018e-03, 1.3404e-03, -2.7307e-04, 4.01e-05, -3.6742e-06, 1.8644e-07, -4.0114e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
