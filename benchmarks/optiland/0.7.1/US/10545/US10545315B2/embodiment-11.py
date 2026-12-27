"""US10545315B2/embodiment-11: camera lens, 5 elements, 10.48 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.48 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.798, None),  # 1: stop
    (2.793, 1.642, (1.545, 56.1)),
    (-118.779, 0.1, None),
    (-10.757, 0.35, (1.65, 21.5)),
    (4.373, 0.75, None),  # 5
    (3.133, 1.147, (1.66, 20.4)),
    (14.528, 0.318, None),
    (-7.457, 0.452, (1.65, 21.5)),
    (-100.925, 0.683, None),
    (-11.94, 0.965, (1.559, 40.4)),  # 10
    (23.946, 1.41, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.068, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2857, -2.6424e-03, -1.7393e-03, 1.0152e-03, -4.4337e-04, 8.779e-05, -7.4898e-06, 0.0),
    3: (-90.0, 2.6021e-03, -2.212e-03, 2.692e-03, -1.5363e-03, 2.8361e-04, -1.2293e-05, 0.0),
    4: (22.88, 3.663e-02, -1.5789e-02, 8.5342e-03, -3.332e-03, 5.4095e-04, -2.0229e-05, 0.0),
    5: (-6.5829, 3.7829e-02, -9.1105e-03, 3.5219e-03, 6.6004e-04, -9.7701e-04, 1.8308e-04, 0.0),
    6: (-0.098749, -2.4803e-02, 3.8452e-03, -1.0777e-03, 2.034e-03, -8.2549e-04, 8.7567e-05, 0.0),
    7: (50.584, -6.9153e-02, 3.4484e-03, 1.9235e-02, -1.132e-02, 2.5213e-03, -2.0791e-04, 0.0),
    8: (-58.248, -1.6129e-04, 2.698e-02, -2.8114e-02, 2.1469e-02, -1.3612e-02, 4.3378e-03, -5.051e-04),
    9: (-90.0, 8.8939e-02, 1.9816e-02, -2.2144e-02, 5.5771e-03, -3.2832e-03, 1.9273e-03, -3.3685e-04),
    10: (-2.754, -1.0753e-02, 1.7748e-02, -2.4147e-02, 1.996e-02, -9.1361e-03, 2.1949e-03, -2.0992e-04),
    11: (-14.934, -2.1219e-02, 3.9494e-03, -2.2284e-03, 9.3755e-04, -2.3047e-04, 2.7898e-05, -1.1351e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-11")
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
