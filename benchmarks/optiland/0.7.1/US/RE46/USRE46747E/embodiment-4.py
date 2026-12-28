"""USRE46747E/embodiment-4: miniature camera lens, 5 elements, 2.87 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.87 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.11452, 0.437, (1.544, 55.9)),  # 1
    (5.1654, 0.03, None),
    (INF, 0.052, None),  # 3: stop
    (3.7948, 0.23, (1.634, 23.8)),
    (1.53985, 0.137, None),  # 5
    (5.9637, 0.335, (1.544, 55.9)),
    (-3.406, 0.339, None),
    (-1.0778, 0.316, (1.634, 23.8)),
    (-1.39374, 0.098, None),
    (1.40786, 0.626, (1.535, 56.3)),  # 10
    (0.95925, 0.4, None),
    (INF, 0.2, (1.516, 64.1)),
    (INF, 0.253, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.161279, -1.53435e-02, 1.13129e-01, -6.60537e-01, 1.63677e+00, -2.11418e+00, 6.59149e-01, 0.0),
    2: (-31.4814, -3.57102e-01, 8.64537e-01, -1.01259e+00, 3.18301e-01, -4.24485e-01, -1.6183e-01, 0.0),
    4: (3.0, -6.60714e-01, 1.74149e+00, -1.45754e+00, -5.04256e-01, -4.21846e-01, 2.70835e-01, 0.0),
    5: (-6.34695, -2.08486e-01, 1.41973e+00, -1.55368e+00, 8.23901e-01, -1.72997e-01, 1.92076e-01, 0.0),
    6: (-30.0, -1.35553e-01, 3.27963e-02, 1.16148e+00, -7.76417e-01, -3.03822e+00, 5.86313e+00, -3.70015e+00),
    7: (-18.6859, -3.15658e-02, -4.49228e-01, 1.023e+00, -4.79755e-02, 2.07706e-02, -7.69161e-01, 0.0),
    8: (-8.00378, 9.47128e-02, -1.37174e+00, 2.03618e+00, -1.0171e+00, 1.96202e-01, -1.66874e-01, -1.13257e-01),
    9: (0.0207442, 2.17568e-01, -4.34101e-01, 1.49949e-01, 3.9452e-01, -9.53889e-02, -3.22708e-01, 1.59175e-01),
    10: (-14.6002, -3.47865e-01, 1.86086e-01, -5.32172e-02, 9.23622e-03, 4.93759e-03, -3.18512e-03, 4.72235e-04),
    11: (-6.42227, -1.48268e-01, 8.08642e-02, -3.5687e-02, 1.02191e-02, -2.22584e-03, 2.67199e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46747E/embodiment-4")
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
