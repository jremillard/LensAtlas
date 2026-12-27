"""US8842375B1/embodiment-6: miniature camera lens, 5 elements, 3.92 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.92 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.769, 0.583, (1.555, 56.5)),  # 1
    (4.106, 0.107, None),
    (INF, 0.28, None),  # 3: stop
    (2.512, 0.251, (1.64, 23.3)),
    (1.827, 0.167, None),  # 5
    (37.181, 0.667, (1.555, 56.5)),
    (-1.989, 0.18, None),
    (-1.372, 0.381, (1.64, 23.3)),
    (-2.152, 0.233, None),
    (2.5, 1.122, (1.555, 56.5)),  # 10
    (1.714, 0.649, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.4407, 7.9605e-02, -1.1558e-02, 1.9594e-02, -3.1238e-02, 3.1744e-02, -1.2319e-02, 0.0),
    2: (-2.0197, -1.65e-02, -2.0411e-02, 7.1979e-02, -1.0553e-01, 6.0794e-02, -1.3485e-02, 0.0),
    4: (-18.201, -5.5316e-02, -1.4829e-01, -2.4625e-02, 1.5455e-01, -1.2604e-01, 3.8939e-02, 0.0),
    5: (1.1217, -1.6565e-01, 2.623e-02, -1.5181e-01, 2.55e-01, -2.0419e-01, 5.68e-02, 0.0),
    6: (-1.0, 9.9478e-03, 2.3694e-02, 6.293e-02, -7.0981e-02, 1.4222e-02, 2.3302e-03, 0.0),
    7: (-10.979, -1.3139e-01, -6.5868e-02, 2.4238e-01, -1.1641e-01, 1.4057e-02, 7.1869e-04, 0.0),
    8: (-4.1469, 2.7484e-03, -4.2715e-01, 8.7541e-01, -6.6035e-01, 2.3115e-01, -3.1871e-02, 0.0),
    9: (-10.893, -2.7729e-01, 2.1623e-01, -8.4024e-02, 4.2296e-02, -1.514e-02, 1.9338e-03, 0.0),
    10: (-11.573, -2.9303e-01, 1.8984e-01, -8.7357e-02, 2.5968e-02, -3.835e-03, 1.7785e-04, 5.8018e-06),
    11: (-0.61914, -1.7867e-01, 7.1071e-02, -2.3459e-02, 5.1339e-03, -7.151e-04, 5.6591e-05, -1.9611e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842375B1/embodiment-6")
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
