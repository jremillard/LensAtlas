"""US10330891B2/embodiment-5: wide-angle lens, 6 elements, 2.54 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.54 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.75, 0.412, (1.544, 55.9)),  # 1
    (4.384, 0.066, None),
    (INF, 0.108, None),  # 3: stop
    (-7.437, 0.362, (1.544, 55.9)),
    (-2.471, 0.03, None),  # 5
    (22.963, 0.245, (1.66, 20.4)),
    (4.181, 0.115, None),
    (2.698, 0.27, (1.544, 55.9)),
    (2.618, 0.216, None),
    (-2.282, 0.811, (1.544, 55.9)),  # 10
    (-0.675, 0.04, None),
    (2.264, 0.5, (1.583, 30.2)),
    (0.653, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.205, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.3509, 2.0407e-03, -1.5311e-01, 4.4213e-01, -8.3069e-01, 4.6457e-01, 0.0, 0.0),
    2: (-41.205, 9.733e-03, -4.5218e-02, -5.3666e-01, 7.3645e-01, 0.0, 0.0, 0.0),
    4: (28.589, -8.4349e-02, -2.1297e-01, 1.6985e-01, -2.5003e-01, 0.0, 0.0, 0.0),
    5: (-3.0288, -4.748e-01, 9.7456e-01, -3.0807e+00, 5.09e+00, -3.8918e+00, 0.0, 0.0),
    6: (-80.646, -4.7314e-01, 1.1754e+00, -4.4916e+00, 7.7637e+00, -6.389e+00, 0.0, 0.0),
    7: (-42.603, -2.4028e-01, 5.4001e-01, -1.4776e+00, 2.0439e+00, -1.7119e+00, 6.6847e-01, 0.0),
    8: (-27.726, -4.2124e-01, 1.5364e-01, -9.8882e-02, -5.7366e-02, 3.8948e-01, -1.9578e-01, 0.0),
    9: (-13.062, -2.1776e-01, 2.4565e-02, 8.7339e-03, 6.7631e-02, -2.1896e-01, 1.2259e-01, 0.0),
    10: (-1.9707, 9.9938e-04, 1.9611e-01, -7.5322e-01, 1.6383e+00, -2.0165e+00, 1.209e+00, -2.7159e-01),
    11: (-1.4588, 1.5454e-01, -2.1761e-01, -2.1552e-01, 6.7642e-01, -6.3293e-01, 2.9289e-01, -5.3969e-02),
    12: (-89.802, 4.2992e-02, -2.5011e-01, 2.316e-01, -1.0894e-01, 2.3487e-02, -1.1284e-03, -1.7368e-04),
    13: (-5.0501, -6.3516e-02, 6.2235e-03, 6.8251e-03, -3.9389e-03, 9.0671e-04, -1.0116e-04, 4.5113e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330891B2/embodiment-5")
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
