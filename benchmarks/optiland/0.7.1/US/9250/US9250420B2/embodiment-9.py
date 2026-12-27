"""US9250420B2/embodiment-9: miniature camera lens, 5 elements, 2.4 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.4 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.082, None),  # 1: stop
    (1.489, 0.277, (1.566, 61.1)),
    (1.84, 0.161, None),
    (2.587, 0.329, (1.544, 55.9)),
    (-2.922, 0.03, None),  # 5
    (4.336, 0.2, (1.64, 23.3)),
    (1.75, 0.347, None),
    (-1.628, 0.587, (1.544, 55.9)),
    (-0.862, 0.03, None),
    (1.24, 0.467, (1.583, 30.2)),  # 10
    (0.671, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5921, -1.0531e-01, 4.2554e-01, -3.2095e+00, 8.9735e+00, -1.5118e+01, 8.6661e+00, -3.4461e-11),
    3: (-5.6478, -1.2684e-01, -5.1754e-01, -4.5411e-01, 4.5484e-01, -3.6175e+00, 4.9796e+00, 3.2121e-12),
    4: (-31.193, 5.2595e-02, -1.6362e+00, 4.9378e+00, -2.2197e+01, 4.2858e+01, -2.5842e+01, 1.8225e-12),
    5: (-62.488, -6.8047e-01, 2.4493e+00, -1.0461e+01, 2.3917e+01, -2.4278e+01, 8.6819e+00, 3.7203e-11),
    6: (-23.69, -5.609e-01, 3.0073e+00, -1.4208e+01, 4.3931e+01, -7.4358e+01, 6.325e+01, -2.1666e+01),
    7: (-9.7048, -1.9692e-02, 3.0005e-01, -1.2233e+00, 3.0949e+00, -4.1415e+00, 2.5901e+00, -5.9421e-01),
    8: (-4.4986, 1.824e-01, -7.7511e-01, 2.0632e+00, -3.0527e+00, 3.4451e+00, -2.4216e+00, 6.9321e-01),
    9: (-2.8803, -2.7685e-01, 2.8575e-01, 2.1056e-01, -1.2038e+00, 1.9922e+00, -1.3264e+00, 3.0698e-01),
    10: (-5.5842, -3.8801e-01, 4.4299e-01, -3.5282e-01, 1.9389e-01, -6.6636e-02, 1.2734e-02, -1.0381e-03),
    11: (-3.6819, -2.449e-01, 2.223e-01, -1.4113e-01, 5.7006e-02, -1.4116e-02, 1.967e-03, -1.195e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9250420B2/embodiment-9")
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
