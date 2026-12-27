"""US10663693B2/embodiment-4: miniature camera lens, 7 elements, 4.4 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.4 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.498, None),  # 1: stop
    (1.773, 0.816, (1.545, 56)),
    (6.781, 0.035, None),
    (4.104, 0.25, (1.671, 19.3)),
    (2.853, 0.277, None),  # 5
    (16.391, 0.25, (1.671, 19.3)),
    (9.162, 0.135, None),
    (4.576, 0.427, (1.544, 56)),
    (8.145, 0.21, None),
    (6.1, 0.28, (1.671, 19.3)),  # 10
    (2.709, 0.155, None),
    (13.974, 0.637, (1.566, 37.4)),
    (-1.37, 0.308, None),
    (-5.263, 0.35, (1.534, 55.9)),
    (1.611, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3802, 5.0662e-03, -1.0819e-03, 8.935e-03, -1.4782e-02, 9.4686e-03, -2.9907e-03, 0.0, 0.0, 0.0),
    3: (19.049, -1.6472e-01, 2.7379e-01, -3.184e-01, 2.1786e-01, -8.2578e-02, 1.2483e-02, 0.0, 0.0, 0.0),
    4: (-0.092105, -1.7519e-01, 2.9664e-01, -3.4414e-01, 2.5498e-01, -9.6181e-02, 1.444e-02, 0.0, 0.0, 0.0),
    5: (-1.0499, -4.0205e-02, 3.3582e-02, -3.7592e-02, 9.0463e-03, 1.2306e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-33.546, -2.9236e-02, 4.8909e-02, -2.1411e-01, 2.9387e-01, -2.5214e-01, 1.5427e-01, -4.019e-02, 0.0, 0.0),
    7: (-90.0, -7.1834e-02, 1.7835e-01, -4.1638e-01, 5.3319e-01, -3.4909e-01, 1.1341e-01, -7.462e-03, 0.0, 0.0),
    8: (-36.69, -1.1043e-01, 2.056e-01, -5.6243e-01, 7.6297e-01, -5.3432e-01, 1.5221e-01, 0.0, 0.0, 0.0),
    9: (28.239, -1.316e-01, 9.3214e-02, -1.1073e-01, -9.721e-02, 2.3945e-01, -1.6235e-01, 3.9546e-02, 0.0, 0.0),
    10: (4.9571, -3.1648e-01, 3.6522e-01, -3.3553e-01, 8.2017e-02, 6.228e-02, -4.0372e-02, 6.4473e-03, 0.0, 0.0),
    11: (-29.606, -2.0024e-01, 2.6445e-01, -3.4574e-01, 2.7065e-01, -1.2877e-01, 3.4822e-02, -4.081e-03, 0.0, 0.0),
    12: (55.744, -6.1836e-02, -4.0074e-02, 2.9229e-01, -7.4059e-01, 8.9439e-01, -6.0743e-01, 2.3712e-01, -4.9368e-02, 4.2267e-03),
    13: (-5.6796, -3.7692e-02, 3.883e-02, -3.9534e-02, -1.2332e-02, 3.2987e-02, -1.6519e-02, 3.7081e-03, -3.9254e-04, 1.55678e-05),
    14: (-0.57178, -7.5037e-02, -1.4766e-02, -1.0565e-02, 3.0115e-02, -1.7182e-02, 5.0427e-03, -8.6589e-04, 8.3241e-05, -3.46924e-06),
    15: (-9.6581, -7.9478e-02, 1.8594e-02, -4.503e-04, -1.7689e-03, 7.7573e-04, -1.8253e-04, 2.6127e-05, -2.1284e-06, 7.5201e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10663693B2/embodiment-4")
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
