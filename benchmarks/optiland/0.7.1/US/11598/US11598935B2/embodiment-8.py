"""US11598935B2/embodiment-8: miniature camera lens, 9 elements, 6.48 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.48 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.643, None),  # 1: stop
    (2.721, 0.845, (1.544, 56)),
    (17.632, 0.03, None),
    (7.773, 0.25, (1.639, 23.3)),
    (4.308, 0.434, None),  # 5
    (10.204, 0.25, (1.669, 19.5)),
    (8.111, 0.151, None),
    (INF, 0.092, None),
    (564.214, 0.496, (1.544, 56)),
    (-22.041, -0.208, None),  # 10
    (INF, 0.41, None),
    (-78.263, 0.589, (1.544, 56)),
    (-5.725, 0.052, None),
    (-6.116, 0.36, (1.686, 18.4)),
    (-34.287, 0.471, None),  # 15
    (5.841, 0.406, (1.686, 18.4)),
    (7.099, 0.374, None),
    (7.281, 0.486, (1.584, 28.2)),
    (-11.997, 0.842, None),
    (-8.291, 0.717, (1.583, 30.2)),  # 20
    (3.578, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.65811, 5.2638e-03, 1.7006e-03, -1.518e-03, 1.316e-03, -6.2472e-04, 1.5622e-04, -1.7292e-05, 0.0, 0.0),
    3: (-71.296, -1.156e-03, 4.832e-03, -3.2612e-03, 1.3998e-03, -4.3817e-04, 8.7278e-05, -9.1524e-06, 0.0, 0.0),
    4: (-3.6358, -8.2514e-03, 7.8728e-03, -2.787e-03, 8.9037e-04, -1.0975e-04, 7.7234e-06, 0.0, 0.0, 0.0),
    5: (1.7984, -9.8125e-03, 4.0797e-03, -5.5509e-04, 5.6201e-04, -1.4223e-04, 5.1273e-05, 0.0, 0.0, 0.0),
    6: (-4.9466, -2.384e-02, -1.9735e-03, 1.3948e-03, 6.5379e-04, -1.3108e-04, -1.5682e-05, 0.0, 0.0, 0.0),
    7: (8.1282, -2.1475e-02, -2.4315e-03, 1.4642e-03, 9.1407e-04, -1.796e-04, -1.6134e-05, 0.0, 0.0, 0.0),
    9: (-1.0, -6.9424e-03, -4.1893e-03, 3.6932e-03, -5.2927e-03, 4.333e-03, -1.8279e-03, 3.9709e-04, -3.4172e-05, 0.0),
    10: (94.811, -1.4555e-02, -1.0815e-02, 1.242e-02, -9.8664e-03, 5.242e-03, -1.6694e-03, 2.893e-04, -2.0188e-05, 0.0),
    12: (-1.0, -1.3769e-02, -1.8472e-02, 1.3098e-02, -7.7018e-03, 3.6569e-03, -1.0811e-03, 1.7416e-04, -1.1666e-05, 2.803e-08),
    13: (5.2172, 4.693e-02, -9.0059e-02, 7.4172e-02, -3.6787e-02, 1.1158e-02, -1.9777e-03, 1.8501e-04, -6.8661e-06, 0.0),
    14: (1.0746, 2.058e-02, -6.6525e-02, 6.5307e-02, -3.4557e-02, 1.0705e-02, -1.9293e-03, 1.8822e-04, -7.7323e-06, 0.0),
    15: (-1.0, -2.8999e-02, -7.264e-04, 8.1007e-03, -5.4868e-03, 1.9826e-03, -4.5065e-04, 6.5727e-05, -5.5423e-06, 2.0097e-07),
    16: (-6.5697, -1.806e-02, 3.0974e-03, -1.6741e-03, 2.9742e-04, -1.8971e-06, -1.1041e-05, 1.8375e-06, -8.783e-08, 0.0),
    17: (-19.94, -1.8476e-02, 3.7028e-03, -2.0244e-03, 5.0815e-04, -6.0001e-05, -2.1029e-07, 9.8659e-07, -1.064e-07, 3.6093e-09),
    18: (1.7628, 9.8437e-04, -4.9765e-03, -1.6894e-04, 1.8429e-04, -1.0209e-05, -2.0396e-06, 2.0234e-07, 4.3602e-10, -3.5117e-10),
    19: (-1.0, 3.3724e-02, -9.6702e-03, -2.5026e-04, 5.9676e-04, -1.3237e-04, 1.4613e-05, -9.0533e-07, 3.0108e-08, -4.1941e-10),
    20: (-2.8949, -1.8328e-02, -2.7587e-03, 1.3533e-03, -1.7476e-04, 1.0822e-05, -3.0202e-07, -1.8529e-10, 2.0583e-10, -3.4018e-12),
    21: (-1.4341, -3.274e-02, 5.0286e-03, -6.1919e-04, 5.7647e-05, -3.8686e-06, 1.7348e-07, -4.818e-09, 7.4703e-11, -4.9861e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18, 9: 20}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-8")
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
