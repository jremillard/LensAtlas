"""US9268116B2/embodiment-1: miniature camera lens, 6 elements, 3.71 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.71 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.224, None),  # 1: stop
    (1.473, 0.514, (1.544, 55.9)),
    (-34.9, 0.078, None),
    (-4.004, 0.23, (1.64, 23.3)),
    (-73.655, 0.371, None),  # 5
    (12.611, 0.24, (1.64, 23.3)),
    (6.039, 0.117, None),
    (-3.801, 0.338, (1.544, 55.9)),
    (-7.943, 0.05, None),
    (-88.815, 0.763, (1.544, 55.9)),  # 10
    (-1.087, 0.306, None),
    (-4.704, 0.476, (1.544, 55.9)),
    (1.32, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.419, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.8338, 1.4216e-01, -8.1062e-02, 2.1141e-01, -6.9134e-01, 9.1718e-01, -5.3981e-01),
    3: (-1.0, -6.7182e-02, 1.047e-01, -8.9736e-02, -3.7516e-01, 6.444e-01, -3.1414e-01),
    4: (-29.113, -2.9974e-02, 1.7401e-01, 2.1078e-01, -1.3132e+00, 1.8768e+00, -7.9026e-01),
    5: (-1.0, 1.6148e-02, 1.5683e-01, -1.5522e-01, -7.6187e-02, 1.9346e-01, -5.433e-02),
    6: (-30.0, -4.0944e-01, 5.6034e-02, -3.9432e-01, 7.0026e-01, -3.4024e-01, 2.9807e-10),
    7: (-30.0, -2.5971e-01, -4.5719e-02, 9.6953e-02, 7.7114e-02, -2.4413e-02, 0.0),
    8: (1.2152, 1.2443e-02, 1.7061e-02, 1.1957e-02, -2.3175e-03, 3.4728e-03, -1.0347e-03),
    9: (-21.714, -3.2285e-02, -2.9268e-02, -5.3633e-03, 4.4995e-03, 4.8113e-03, 9.1697e-04),
    10: (0.0, 5.6027e-02, -2.6903e-03, -1.2799e-01, 1.3447e-01, -6.4131e-02, 1.2067e-02),
    11: (-4.6442, -3.6485e-02, 1.647e-01, -1.1043e-01, 3.2565e-02, -4.5561e-03, 2.2699e-04),
    12: (-27.577, -3.81e-02, -2.6604e-02, 2.5484e-02, -7.4111e-03, 9.5762e-04, -4.5791e-05),
    13: (-8.0744, -6.311e-02, 2.1789e-02, -6.6809e-03, 1.323e-03, -1.6652e-04, 9.9818e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9268116B2/embodiment-1")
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
