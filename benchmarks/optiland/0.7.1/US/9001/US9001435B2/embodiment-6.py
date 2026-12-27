"""US9001435B2/embodiment-6: miniature camera lens, 5 elements, 4.23 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.23 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.578, 0.714, (1.544, 55.9)),
    (25.859, 0.05, None),
    (-43.851, 0.23, (1.64, 23.3)),
    (5.586, 0.533, None),  # 5
    (24.296, 0.339, (1.64, 23.3)),
    (14.868, 0.454, None),
    (-30.877, 0.449, (1.64, 23.3)),
    (23.924, 0.1, None),
    (2.165, 1.127, (1.544, 55.9)),  # 10
    (1.731, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.117, -1.8408e-02, 5.3217e-02, -1.2442e-01, 1.1219e-01, -4.9541e-02, -1.4144e-03, 0.0),
    3: (-30.0, -5.7183e-02, -8.521e-02, 3.491e-01, -4.7765e-01, 2.8085e-01, -6.5095e-02, 0.0),
    4: (-29.359, -4.9402e-02, 3.7745e-02, 2.3339e-01, -3.8817e-01, 2.6166e-01, -6.0713e-02, 0.0),
    5: (-13.54, 2.1372e-02, 9.4486e-02, -1.9447e-02, 9.2701e-03, -1.1484e-02, 2.728e-02, 0.0),
    6: (4.992, -1.0765e-01, -1.0323e-01, -2.405e-02, 6.3307e-01, -1.2621e+00, 1.0169e+00, -2.9476e-01),
    7: (-1.0, -8.6199e-02, -2.4123e-02, -2.4356e-01, 6.2038e-01, -6.5292e-01, 3.296e-01, -6.2868e-02),
    8: (4.3295, 2.2922e-01, -3.4272e-01, 2.4649e-01, -1.2988e-01, 3.8279e-02, -5.3444e-03, 3.3966e-04),
    9: (-22.217, 8.9359e-02, -9.6407e-02, 3.9029e-02, -1.2125e-02, 2.9539e-03, -4.193e-04, 2.3488e-05),
    10: (-2.4078, -2.2282e-01, 1.0533e-01, -2.9458e-02, 5.3236e-03, -5.9933e-04, 3.7911e-05, -1.0277e-06),
    11: (-3.5742, -1.041e-01, 4.589e-02, -1.5907e-02, 3.587e-03, -4.8178e-04, 3.4471e-05, -1.0043e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001435B2/embodiment-6")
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
