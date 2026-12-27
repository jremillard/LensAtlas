"""US10437017B2/embodiment-2: miniature camera lens, 5 elements, 6.03 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.03 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.573, None),  # 1: stop
    (1.429, 0.781, (1.545, 56.1)),
    (13.38, 0.397, None),
    (-5.774, 0.23, (1.661, 20.3)),
    (5.052, 0.516, None),  # 5
    (15.505, 0.274, (1.661, 20.3)),
    (184.72, 1.015, None),
    (11.433, 0.27, (1.544, 56)),
    (2.026, 0.33, None),
    (100.0, 0.677, (1.661, 20.3)),  # 10
    (-12.899, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.095786, -3.0705e-03, -3.4447e-03, 8.1339e-04, 2.6667e-03, 0.0, 0.0, 0.0),
    3: (-45.455, 3.5075e-02, -1.7403e-02, 4.3711e-02, -2.4649e-02, 0.0, 0.0, 0.0),
    4: (-79.779, 1.3385e-01, -5.0082e-02, 2.2477e-02, -6.8779e-02, 0.0, 0.0, 0.0),
    5: (-29.29, 2.1893e-01, 2.0624e-01, -9.7324e-01, 2.5916e+00, -3.3233e+00, 1.607e+00, 0.0),
    6: (10.337, -1.0042e-01, 1.3471e-01, 2.1127e-01, -2.7973e-01, 8.3491e-02, 0.0, 0.0),
    7: (92.13, -9.7347e-02, 1.9782e-01, -9.1872e-02, 2.5736e-01, -2.8734e-01, 8.9078e-02, 0.0),
    8: (-34.532, -4.2242e-01, 2.2634e-01, -4.4575e-03, -3.7181e-02, 1.3449e-02, -1.5096e-03, 0.0),
    9: (-2.769, -4.092e-01, 3.5876e-01, -2.1212e-01, 8.4023e-02, -2.0844e-02, 2.7576e-03, -1.4114e-04),
    10: (25.403, -1.1153e-01, 1.5932e-01, -1.1464e-01, 4.5575e-02, -1.0216e-02, 1.211e-03, -5.9015e-05),
    11: (13.289, -1.4658e-01, 1.3814e-01, -6.6994e-02, 1.7025e-02, -2.1581e-03, 1.0856e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10437017B2/embodiment-2")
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
