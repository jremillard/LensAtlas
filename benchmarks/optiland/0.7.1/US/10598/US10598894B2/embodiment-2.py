"""US10598894B2/embodiment-2: miniature camera lens, 7 elements, 3.936 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.936 / 2.05
HALF_FIELD = 37.535

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.078, None),  # 1: stop
    (3.8175, 0.185, (1.6713, 19.24)),
    (2.5338, 0.144, None),
    (3.0992, 0.63, (1.5445, 55.99)),
    (-11.6352, 0.031, None),  # 5
    (4.9206, 0.314, (1.6713, 19.24)),
    (5.1342, 0.576, None),
    (13.6069, 0.429, (1.6713, 19.24)),
    (4.8367, 0.361, None),
    (-12.4105, 1.08, (1.7645, 49.1)),  # 10
    (-1.2082, 0.021, None),
    (77.1928, 0.327, (1.5352, 56.12)),
    (2.4994, 0.206, None),
    (3.803, 0.254, (1.5352, 56.12)),
    (1.3089, 1.189, None),  # 15
    (INF, 0.216, (1.5168, 64.17)),
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.2516, -2.7551e-02, -2.4254e-03, 5.6647e-03, 2.1142e-03, -3.9091e-03, 1.1789e-03, 0.0),
    3: (-3.5466, -1.9212e-02, -2.8432e-03, 1.091e-02, 3.4055e-03, -1.0274e-02, 3.145e-03, 0.0),
    4: (-8.911, -1.917e-02, -2.3758e-02, -2.1196e-02, -1.946e-03, 1.0038e-02, -1.3661e-02, 0.0),
    5: (81.402, -8.5687e-02, -1.6531e-02, -2.3084e-03, 4.2368e-03, -9.4148e-04, -5.8258e-03, 1.8042e-03),
    6: (0.0, -7.7606e-03, 6.8105e-03, 6.5595e-03, -3.533e-03, -1.9979e-04, 1.0921e-04, -1.09e-04),
    7: (0.0, 1.0248e-02, 1.013e-02, 2.1468e-03, -1.0299e-03, -1.9392e-03, 6.5185e-04, -5.6604e-04),
    8: (-218.28, -1.1304e-01, -1.4127e-02, -1.1759e-02, 6.6924e-03, 5.4235e-03, 8.4239e-04, -1.6191e-03),
    9: (7.9863, -6.6826e-02, -5.5716e-03, -3.849e-04, -9.327e-04, 1.0079e-04, 0.0, 0.0),
    10: (16.189, -3.1843e-03, 1.5377e-02, -6.2212e-03, -1.0802e-04, 2.2741e-04, 0.0, 0.0),
    11: (-3.749, -6.1417e-02, 1.7753e-02, -1.8801e-03, 2.3471e-04, 0.0, 0.0, 0.0),
    12: (416.18, -1.3701e-02, 1.6505e-03, 1.1469e-04, -4.0993e-05, 0.0, 0.0, 0.0),
    13: (-2.1094, -3.7453e-03, -2.2235e-04, -2.9e-05, -8.4332e-07, 0.0, 0.0, 0.0),
    14: (-0.89146, -4.3585e-04, -1.5439e-04, 2.6592e-06, -9.6717e-08, 0.0, 0.0, 0.0),
    15: (-6.5411, -8.8634e-03, 1.8745e-03, -1.6488e-04, 7.1008e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10598894B2/embodiment-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
