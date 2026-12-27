"""US8605367B2/table-4: miniature camera lens, 5 elements, 1.76 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.76 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.072, None),  # 1: stop
    (0.71504, 0.309, (1.544, 55.9)),
    (2.53412, 0.096, None),
    (13.6017, 0.2, (1.65, 21.4)),
    (1.79345, 0.076, None),  # 5
    (1.91476, 0.217, (1.544, 55.9)),
    (2.79817, 0.103, None),
    (-4.2197, 0.333, (1.544, 55.9)),
    (-0.4591, 0.061, None),
    (-4.6537, 0.242, (1.544, 55.9)),  # 10
    (0.49541, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.114, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.390831, 1.99011e-01, 4.00621e-02, 4.05372e+00, -2.40936e+01, 0.0, 0.0, 0.0),
    3: (-0.810621, -2.1924e-01, -4.74201e+00, 1.96129e+01, -1.42361e+02, 0.0, 0.0, 0.0),
    4: (-1.0, -8.57474e-01, -4.50327e+00, 3.47698e+00, -4.21379e+01, -1.24678e+02, 0.0, 0.0),
    5: (12.0734, -5.60164e-01, -1.1676e+00, 2.3198e+00, 0.0, 0.0, 0.0, 0.0),
    6: (-17.8209, -2.44431e-01, -8.98074e-01, 4.09306e+00, 2.43292e-01, -3.55733e+01, 0.0, 0.0),
    7: (-56.7322, -2.11372e-01, -7.92798e-01, -3.48165e+00, -1.51847e+00, 1.63578e+01, 0.0, 0.0),
    8: (6.82703, -4.98077e-02, -7.79685e-01, 4.17968e+01, -3.99807e+02, 1.6924e+03, -3.76135e+03, 3.40479e+03),
    9: (-3.4179, -4.97269e-01, 6.54339e-01, 1.81022e+01, -4.59463e+01, -2.99691e+01, 1.793e+02, -1.37145e+02),
    10: (1.0, -1.9962e+00, 7.48071e+00, -1.81622e+01, 2.79065e+01, -2.7495e+01, 1.56818e+01, -3.68832e+00),
    11: (-6.63375, -1.2148e+00, 3.66648e+00, -8.51217e+00, 1.27942e+01, -1.21575e+01, 6.45074e+00, -1.44222e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605367B2/table-4")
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
