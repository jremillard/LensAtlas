"""US9733456B1/embodiment-9: miniature camera lens, 6 elements, 8.111 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.111 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.296, None),  # 1: stop
    (5.276550083, 1.096, (1.535, 56.27)),
    (14.77369793, 0.0, None),
    (INF, 0.623, None),
    (14.23643659, 0.42, (1.642, 22.46)),  # 5
    (7.016634586, 0.568, None),
    (200.0, 0.781, (1.545, 55.96)),
    (15.10029198, 0.149, None),
    (3.970039341, 1.11, (1.545, 55.96)),
    (-200.0, 1.705, None),  # 10
    (-2.575258762, 1.042, (1.545, 55.96)),
    (-1.915436043, 0.1, None),
    (6.766295348, 1.695, (1.642, 22.46)),
    (2.431589589, 1.111, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.9951857, -6.815459e-04, 1.430399e-03, -1.122069e-03, 4.969853e-04, -1.296228e-04, 1.811822e-05, -1.086722e-06, 1.181645e-09),
    3: (0.0, -4.929828e-03, -2.850718e-04, 1.023388e-04, -2.007584e-05, -7.677647e-06, 2.032474e-06, -1.864922e-07, 0.0),
    5: (0.0, -2.223318e-02, -1.64674e-03, 1.88247e-03, -6.769316e-04, 1.438973e-04, -1.819393e-05, 9.695504e-07, 0.0),
    6: (-21.28434, -9.302663e-03, -2.514114e-03, 1.371856e-03, -3.29224e-04, 4.648969e-05, -3.973808e-06, 1.551948e-07, 0.0),
    7: (0.0, 9.204328e-03, -4.523268e-03, 1.329205e-03, -3.125293e-04, 4.35335e-05, -3.382679e-06, 1.162018e-07, 0.0),
    8: (0.0, -2.201766e-02, 4.730486e-03, -1.318872e-03, 2.680213e-04, -3.782484e-05, 2.987694e-06, -9.211597e-08, 0.0),
    9: (-14.44375, 6.949598e-04, -1.929878e-03, 4.745894e-04, -9.904901e-05, 1.245726e-05, -8.332767e-07, 2.302543e-08, 0.0),
    10: (0.0, -1.687885e-04, -1.853189e-04, -1.24742e-04, 2.242136e-05, -1.900231e-06, 8.622929e-08, -1.441635e-09, 0.0),
    11: (-0.5516663, 7.538709e-04, -1.791304e-03, 7.390033e-04, -1.511837e-04, 1.861226e-05, -1.128389e-06, 2.621705e-08, 0.0),
    12: (-1.139028, 1.105691e-02, -3.996161e-03, 8.337684e-04, -1.133753e-04, 9.825717e-06, -4.536404e-07, 8.297375e-09, 0.0),
    13: (-19.65953, -4.092312e-04, -5.727671e-04, 8.461463e-05, -8.288718e-06, 4.668677e-07, -1.375178e-08, 1.658116e-10, 0.0),
    14: (-5.776319, -2.247934e-03, 7.809504e-05, -2.568293e-06, 4.309488e-09, 2.593072e-09, -7.743524e-11, 7.226847e-13, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733456B1/embodiment-9")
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
