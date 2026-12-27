"""US8760776B2/embodiment-6: miniature camera lens, 4 elements, 1.81 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.81 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.095, None),  # 1: stop
    (0.70085, 0.315, (1.544, 55.9)),
    (2.49153, 0.115, None),
    (11.1253, 0.2, (1.64, 23.3)),
    (1.95787, 0.166, None),  # 5
    (-2.50435, 0.406, (1.544, 55.9)),
    (-0.46188, 0.074, None),
    (17.924917, 0.207, (1.544, 55.9)),
    (0.501834, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.218, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.291588, 1.62026e-01, -7.86714e-02, 5.93442e+00, -2.76003e+01, 0.0, 0.0, 0.0),
    3: (-16.34, -1.38931e-01, -4.54431e+00, 2.79725e+01, -1.42257e+02, 0.0, 0.0, 0.0),
    4: (-58.5214, -1.11385e+00, -6.32772e+00, 2.33079e+01, -1.46006e+01, -2.93278e+02, 0.0, 0.0),
    5: (15.0392, -4.63535e-01, -2.77733e+00, 7.00915e+00, 0.0, 0.0, 0.0, 0.0),
    6: (13.2059, 4.85049e-01, -7.88033e-01, 3.83175e+01, -3.84379e+02, 1.6985e+03, -3.84837e+03, 3.17423e+03),
    7: (-4.02199, -7.47856e-01, 2.09657e+00, 1.7259e+01, -4.76548e+01, -2.89217e+01, 1.84516e+02, -1.46483e+02),
    8: (-90.0, -2.11213e+00, 9.02075e+00, -2.11917e+01, 3.22501e+01, -3.09301e+01, 1.68441e+01, -3.95848e+00),
    9: (-7.55064, -1.24877e+00, 3.8118e+00, -8.55263e+00, 1.26133e+01, -1.17897e+01, 6.24986e+00, -1.40279e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-6")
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
