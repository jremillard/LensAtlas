"""US12436364B2/embodiment-1: telephoto lens, 4 elements, 15.83 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 15.83 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.394, None),  # 1: stop
    (10.4972, 0.929, (1.569, 56)),
    (90.9091, 0.065, None),
    (3.7285, 1.048, (1.544, 56)),
    (7.5031, 0.04, None),  # 5
    (4.0518, 0.664, (1.614, 25.6)),
    (2.1575, 0.813, None),
    (12.2579, 0.489, (1.544, 56)),
    (24.3371, 0.59, None),
    (INF, 0.352, None),  # 10
    (INF, 12.912, (1.516, 64.1)),
    (INF, 0.51, None),
    (INF, 0.21, (1.516, 64.1)),
    (INF, 0.398, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    2: (1.47634, 3.115821e-04, -2.925622e-05, -2.709218e-06, 1.2216e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-99.0, -1.528952e-03, 9.290574e-06, 1.408208e-05, 4.753148e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.53543, 3.0419e-03, 5.069867e-04, 3.550884e-04, -2.349024e-04, 5.683658e-05, -6.824818e-06, 3.16325e-07, 0.0, 0.0, 0.0),
    5: (0.25474, 8.510634e-03, -2.180701e-03, 8.367125e-03, -7.532903e-03, 3.372925e-03, -9.154304e-04, 1.578135e-04, -1.697743e-05, 1.040824e-06, -2.765024e-08),
    6: (-2.00277, 2.369503e-03, -7.752955e-03, 7.831378e-03, -5.85079e-03, 2.619016e-03, -7.087547e-04, 1.182648e-04, -1.174892e-05, 6.130382e-07, -1.169583e-08),
    7: (0.0, -4.89005e-03, -1.148639e-02, -6.437476e-03, 1.038762e-02, -6.477121e-03, 2.441265e-03, -5.769203e-04, 7.91045e-05, -4.836227e-06, 0.0),
    8: (0.0, 2.769041e-02, -4.398798e-03, -9.42442e-03, 9.555224e-03, -4.855571e-03, 1.47943e-03, -2.750545e-04, 3.005749e-05, -1.566906e-06, 0.0),
    9: (0.0, 1.866393e-02, -7.385457e-04, -7.98678e-03, 7.721632e-03, -3.846695e-03, 1.0927e-03, -1.718324e-04, 1.323082e-05, -3.579221e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436364B2/embodiment-1")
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
