"""US12429670B2/embodiment-2: wide-angle lens, 5 elements, 0.85 mm, f/1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.85 / 1.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.6885, 0.55, (1.57, 28.3)),  # 1
    (1.3794, 0.75, None),
    (20.4686, 0.55, (1.553, 37.4)),
    (3.8895, 0.444, None),
    (INF, 0.014, None),  # 5: stop
    (6.5062, 0.845, (1.705, 28.3)),
    (-1.2, 0.053, None),
    (INF, -0.013, None),
    (7.8699, 0.488, (1.526, 55.9)),
    (4.7648, 0.637, None),  # 10
    (9.8806, 0.571, (1.634, 20.4)),
    (-1.9148, 0.32, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.491, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (1.07134, 9.2564843e-02, -4.7079476e-02, 1.643864e-02, -3.927495e-03, 6.4350882e-04, -6.7995774e-05, 4.1179148e-06, -1.0729305e-07, 0.0),
    2: (-0.418904, -4.2459734e-02, 1.239999e-01, -3.5094938e-01, 3.4616943e-01, -1.9416513e-01, 7.6586854e-02, -2.2038003e-02, 3.5391841e-03, 0.0),
    3: (99.0, -1.4410341e-01, 3.7474745e-01, -7.6345604e-01, 1.1743207e+00, -1.1058499e+00, 5.6683803e-01, -1.2415691e-01, 0.0, 0.0),
    4: (15.1359, 1.2055351e-01, 1.2659283e+00, -7.8984751e+00, 4.5828777e+01, -1.5944623e+02, 3.3328907e+02, -3.7192796e+02, 1.6667986e+02, 0.0),
    6: (8.70532, -5.0568261e-02, 1.0283856e-01, -3.3365066e-01, 9.8330503e-01, -1.1497503e+00, 4.7909776e-01, 4.1835053e-02, 0.0, 0.0),
    7: (0.307642, 1.1090598e-01, 2.6596424e-01, -8.4771644e-01, 1.4280312e+00, -1.1579728e+00, 4.0877402e-01, 3.4756483e-02, 0.0, 0.0),
    9: (28.5832, -6.2110811e-02, 8.4700147e-01, -2.5363824e+00, 5.4406477e+00, -8.1566047e+00, 8.031554e+00, -4.5946796e+00, 1.1438384e+00, 0.0),
    10: (-8.08566, -3.2643711e-01, 8.7515175e-01, -2.7031294e+00, 7.8089564e+00, -1.5236204e+01, 1.8277893e+01, -1.2368572e+01, 3.9195119e+00, -2.9065839e-01),
    11: (69.9002, -3.7480356e-01, 1.0349676e+00, -9.7441761e+00, 5.0084968e+01, -1.5543239e+02, 2.9339685e+02, -3.3064324e+02, 2.0373496e+02, -5.2486749e+01),
    12: (-5.03643, -1.2786503e-01, 2.9387802e-01, -1.6861324e+00, 5.6588515e+00, -1.1448692e+01, 1.4024219e+01, -1.0222621e+01, 4.0733034e+00, -6.7618882e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12429670B2/embodiment-2")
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
