"""US12443014B2/embodiment-1: telephoto lens, 5 elements, 17.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 17.3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (8.4021, 1.093, (1.544, 56)),
    (-34.8507, 0.067, None),
    (6.5893, 1.05, (1.544, 56)),
    (-57.9615, 0.178, None),  # 5
    (-19.3312, 0.679, (1.53, 55.8)),
    (-30.3616, 0.189, None),
    (-450.8252, 0.777, (1.639, 23.5)),
    (2.5371, 0.251, None),
    (5.4294, 0.789, (1.68, 18.2)),  # 10
    (25.1276, 0.748, None),
    (INF, 0.727, None),
    (INF, 12.299, (1.517, 64.2)),
    (INF, 0.81, None),
    (INF, 0.21, (1.516, 64.1)),  # 15
    (INF, 0.043, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.603015, 1.9955e-04, -7.1617e-05, 4.81589e-06, 4.38661e-07, 0.0, 0.0, 0.0),
    3: (51.1994, 2.21309e-04, -2.48676e-05, 5.4035e-06, 4.94603e-07, 2.6543e-08, -4.57406e-09, 0.0),
    4: (-4.91976, 9.61698e-04, -4.84213e-05, 1.47911e-05, -3.44284e-06, 8.10809e-08, 6.65464e-08, -6.84592e-09),
    5: (88.8545, 9.74953e-05, 1.00712e-04, -2.94105e-06, 1.79544e-07, -8.38243e-08, 0.0, 0.0),
    6: (-52.0508, 1.75034e-03, 1.16352e-05, -2.17948e-05, -2.16251e-07, -6.75135e-10, 2.82029e-08, 0.0),
    7: (92.3891, 3.61354e-03, -4.06615e-04, 1.44453e-04, -6.10425e-05, 9.18201e-06, -2.17113e-07, -2.81023e-08),
    8: (31.0921, -1.32356e-02, 2.2316e-03, 2.22721e-04, -1.28744e-04, 1.76965e-05, -7.19454e-07, -1.65376e-08),
    9: (-0.725164, -9.60889e-03, 7.41337e-04, -3.6629e-04, 1.76817e-04, -1.41336e-05, -5.61918e-06, 7.81769e-07),
    10: (3.09538, 1.79876e-02, -1.78074e-03, -5.94565e-04, 2.627e-04, -2.9809e-05, 1.03393e-07, 4.97472e-08),
    11: (-55.0342, 1.38781e-02, 4.5998e-04, 1.07593e-04, -4.84404e-05, -7.41058e-06, 1.01763e-05, -1.49522e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12443014B2/embodiment-1")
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
