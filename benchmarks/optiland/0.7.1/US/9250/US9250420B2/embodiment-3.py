"""US9250420B2/embodiment-3: miniature camera lens, 5 elements, 2.6 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.6 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.409, 0.307, (1.544, 55.9)),
    (1.547, 0.099, None),
    (INF, 0.053, None),
    (2.303, 0.391, (1.544, 55.9)),  # 5
    (-3.121, 0.03, None),
    (71.564, 0.24, (1.64, 23.3)),
    (3.481, 0.448, None),
    (-0.917, 0.415, (1.544, 55.9)),
    (-0.647, 0.03, None),  # 10
    (1.595, 0.486, (1.64, 23.3)),
    (0.804, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1235, -8.5771e-02, 4.6767e-01, -3.335e+00, 9.9198e+00, -1.5158e+01, 8.5607e+00, 0.0),
    3: (-2.4207, -1.0086e-01, -4.5682e-01, -3.5654e-01, 9.2631e-01, -3.6486e+00, 4.8887e+00, 0.0),
    5: (-20.204, 4.2237e-02, -1.4964e+00, 5.1314e+00, -2.273e+01, 4.2844e+01, -2.5844e+01, 0.0),
    6: (-1.9753, -6.6407e-01, 2.477e+00, -1.0492e+01, 2.3821e+01, -2.4151e+01, 8.6529e+00, 0.0),
    7: (-90.0, -5.5061e-01, 2.9964e+00, -1.415e+01, 4.4012e+01, -7.4358e+01, 6.302e+01, -2.1663e+01),
    8: (-3.9513, -1.1532e-02, 2.9057e-01, -1.2352e+00, 3.0958e+00, -4.1322e+00, 2.599e+00, -6.0508e-01),
    9: (-3.0436, -1.7215e-01, 5.6625e-01, -1.2797e+00, 3.3975e+00, -4.2753e+00, 2.4476e+00, -5.4647e-01),
    10: (-3.2603, -5.049e-01, 1.2531e+00, -2.5976e+00, 4.086e+00, -3.3123e+00, 1.264e+00, -1.8277e-01),
    11: (-2.7409, -1.41e-01, 7.5197e-02, -1.9428e-02, -2.0613e-03, 2.9445e-03, -7.2627e-04, 5.4895e-05),
    12: (-6.2379, -3.5376e-02, -7.1139e-03, 1.5246e-02, -8.7384e-03, 2.4555e-03, -3.3709e-04, 1.6854e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9250420B2/embodiment-3")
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
