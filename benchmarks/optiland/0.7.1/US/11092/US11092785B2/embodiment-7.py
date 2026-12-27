"""US11092785B2/embodiment-7: miniature camera lens, 5 elements, 3.63 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.63 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.303, None),  # 1: stop
    (1.314, 0.577, (1.545, 56.1)),
    (6.398, 0.084, None),
    (126.905, 0.23, (1.669, 19.5)),
    (5.123, 0.163, None),  # 5
    (INF, 0.155, None),
    (-15.285, 0.37, (1.566, 37.4)),
    (-11.381, 0.435, None),
    (3.689, 0.359, (1.566, 37.4)),
    (6.11, 0.296, None),  # 10
    (3.062, 0.662, (1.534, 55.9)),
    (1.407, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.11799, -2.1887e-02, 2.5182e-02, -7.2359e-03, -4.236e-01, 9.8687e-01, -1.0002e+00, 3.1665e-01, 0.0, 0.0),
    3: (8.2163, -1.1608e-01, -2.2205e-01, 1.6978e+00, -5.3032e+00, 8.8423e+00, -7.8043e+00, 2.7928e+00, 0.0, 0.0),
    4: (-99.0, -1.0218e-01, 4.5567e-02, 1.8908e+00, -7.1979e+00, 1.3479e+01, -1.2798e+01, 4.871e+00, 0.0, 0.0),
    5: (-16.84, 7.0889e-05, 3.7828e-01, -3.9049e-01, 1.2281e+00, -3.2033e+00, 4.6988e+00, -2.4997e+00, 0.0, 0.0),
    7: (36.67, -2.7424e-01, 3.4988e-01, -2.3451e+00, 9.2172e+00, -2.0392e+01, 2.3099e+01, -1.0199e+01, 0.0, 0.0),
    8: (38.047, -1.9039e-01, -4.1807e-01, 2.1186e+00, -6.1244e+00, 1.1022e+01, -1.2225e+01, 7.8865e+00, -2.454e+00, 2.0764e-01),
    9: (-13.88, 4.3829e-02, -4.4633e-01, 1.052e+00, -1.7713e+00, 1.8427e+00, -1.2473e+00, 5.3779e-01, -1.3087e-01, 1.3415e-02),
    10: (-89.999, -4.4009e-02, -8.7332e-02, 2.7821e-01, -4.2727e-01, 3.3154e-01, -1.4144e-01, 3.4021e-02, -4.3468e-03, 2.2986e-04),
    11: (-1.6733, -4.7131e-01, 2.3008e-01, -1.6979e-02, -2.358e-02, 1.0649e-02, -2.2329e-03, 2.6239e-04, -1.6672e-05, 4.4645e-07),
    12: (-1.0, -3.8467e-01, 2.716e-01, -1.5647e-01, 6.364e-02, -1.7118e-02, 2.918e-03, -2.994e-04, 1.6753e-05, -3.9107e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092785B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
