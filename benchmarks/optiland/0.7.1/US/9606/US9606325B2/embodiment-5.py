"""US9606325B2/embodiment-5: miniature camera lens, 5 elements, 5.09 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.09 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.161, None),  # 1: stop
    (2.219, 0.527, (1.544, 55.9)),
    (-4.587, 0.057, None),
    (-11.902, 0.45, (1.639, 23.5)),
    (5.087, 0.375, None),  # 5
    (-2.371, 0.283, (1.544, 55.9)),
    (-2.4, 1.31, None),
    (10.245, 0.75, (1.544, 55.9)),
    (8.828, 0.219, None),
    (2.943, 0.649, (1.544, 55.9)),  # 10
    (1.722, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.35589, 8.4096e-03, 1.4703e-02, -3.0489e-02, 5.786e-02, -3.1332e-02, 0.0),
    3: (9.2359, 8.9836e-02, -1.4829e-01, 2.5258e-01, -1.6953e-01, 8.6002e-03, 0.0),
    4: (28.553, 3.8166e-02, -1.6422e-01, 3.015e-01, -2.173e-01, 2.9168e-03, 0.0),
    5: (-15.271, -2.0012e-02, 4.4756e-02, -1.8022e-01, 4.7256e-01, -3.4744e-01, 6.0417e-03),
    6: (4.6204, 4.1789e-02, -6.5949e-03, 7.2862e-02, 2.4212e-01, -1.7851e-01, -6.5435e-03),
    7: (3.4741, 2.7678e-02, 7.6148e-04, 1.0756e-02, 1.1961e-01, -7.6186e-02, 0.0),
    8: (-72.365, 1.8822e-02, -5.4753e-02, 1.9475e-02, -2.1517e-03, -1.93e-03, 0.0),
    9: (20.282, 1.0352e-02, -4.2697e-02, 3.0125e-02, -9.5875e-03, 1.0875e-03, 0.0),
    10: (-2.7657, -1.5959e-01, 3.0496e-02, 1.655e-02, -8.5021e-03, 1.103e-03, 0.0),
    11: (-1.0548, -1.951e-01, 7.815e-02, -2.4884e-02, 5.4494e-03, -7.8841e-04, 5.5097e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606325B2/embodiment-5")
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
