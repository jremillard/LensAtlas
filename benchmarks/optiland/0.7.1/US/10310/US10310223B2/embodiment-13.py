"""US10310223B2/embodiment-13: miniature camera lens, 6 elements, 9 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.72, None),  # 1: stop
    (3.691, 1.573, (1.544, 55.9)),
    (-7.182, 0.154, None),
    (-3.603, 0.448, (1.639, 23.3)),
    (-200.0, 0.124, None),  # 5
    (1.524, 0.463, (1.66, 20.4)),
    (1.453, 2.436, None),
    (-1.539, 0.5, (1.639, 23.3)),
    (-2.069, 0.1, None),
    (9.785, 0.539, (1.544, 55.9)),  # 10
    (-4.121, 0.511, None),
    (-4.129, 1.312, (1.515, 56.5)),
    (-15.04, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.153, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.42435, 9.2705e-04, 1.1417e-04, 0.0, 0.0, 0.0, 0.0),
    3: (3.2757, 1.326e-02, 1.3973e-04, -9.1755e-04, 2.2876e-04, -1.8101e-05, 0.0),
    4: (-31.771, 2.3493e-02, -3.1715e-03, -8.4211e-04, 3.3346e-04, -3.1345e-05, 0.0),
    5: (90.0, 4.0523e-02, -6.2854e-03, -6.4231e-04, 4.2855e-04, -4.528e-05, 0.0),
    6: (-4.0292, 3.4304e-02, -7.467e-03, 1.3032e-03, -4.4667e-04, 5.2218e-05, 0.0),
    7: (-1.3035, -3.5477e-02, 1.9672e-02, -6.5866e-03, 6.3761e-04, 0.0, 0.0),
    8: (-3.1567, -1.6207e-02, 5.2855e-03, 2.6418e-04, -4.8253e-04, 7.6712e-05, 0.0),
    9: (-5.1842, -5.1491e-02, 2.2041e-02, -5.6255e-03, 1.0997e-03, -1.7626e-04, 1.8973e-05),
    10: (18.517, -3.6283e-02, 6.6139e-03, -2.1053e-03, -4.2499e-05, 2.9891e-05, 0.0),
    11: (0.50059, 5.0576e-02, -8.7498e-03, -6.014e-04, 1.8082e-04, -6.0305e-06, 0.0),
    12: (0.072976, 6.7262e-02, -1.6392e-02, 2.988e-03, -4.0908e-04, 3.387e-05, -1.159e-06),
    13: (22.455, 6.0114e-03, -3.872e-03, 8.2499e-04, -9.2664e-05, 4.196e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-13")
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
