"""US11828910B2/embodiment-6: wide-angle lens, 5 elements, 3.2 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.2 / 2.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.064, None),  # 1: stop
    (2.033, 0.912, (1.545, 56.1)),
    (-83.673, 0.088, None),
    (INF, 0.115, None),
    (80.754, 0.217, (1.686, 18.4)),  # 5
    (12.01, 0.277, None),
    (-2.82, 0.372, (1.566, 37.4)),
    (7.505, 0.055, None),
    (1.378, 0.524, (1.544, 56)),
    (-5.858, 0.33, None),  # 10
    (1.368, 0.392, (1.534, 55.9)),
    (0.731, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (1.679, -3.3433e-02, -1.2632e-01, -1.5813e-01, 2.9822e+00, -1.0962e+01, 1.6815e+01, -9.5093e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (99.0, -1.8827e-01, -8.2803e-02, -5.4989e-01, 3.3946e+00, -6.7665e+00, 6.4129e+00, -2.3797e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-99.0, -2.7486e-01, -6.0989e-02, -2.3274e+00, 1.0917e+01, -1.7685e+01, 1.3154e+01, -3.8162e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-97.703, -1.6729e-02, -2.9899e-01, -3.8667e-01, 3.1372e+00, -4.6943e+00, 2.9685e+00, -6.9781e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-54.085, -1.5715e-01, 1.3236e+00, -5.3926e+00, 1.2575e+01, -1.8773e+01, 1.7901e+01, -1.0401e+01, 3.3152e+00, -4.4051e-01, 0.0, 0.0, 0.0),
    8: (16.087, -4.9523e-01, 6.7953e-01, -9.4548e-01, 8.1793e-01, -1.5445e-01, -4.3653e-01, 4.2423e-01, -1.4752e-01, 1.7095e-02, 0.0, 0.0, 0.0),
    9: (-7.7131, 2.6089e-02, -1.4534e-01, 2.5659e-01, -5.2544e-01, 6.9923e-01, -5.5961e-01, 2.6385e-01, -7.1185e-02, 1.0134e-02, -5.8943e-04, 0.0, 0.0),
    10: (-0.59583, 2.6238e-01, -2.4016e-01, 2.4095e-02, 8.6566e-02, -4.8457e-02, -8.4801e-03, 1.6838e-02, -6.4334e-03, 1.0665e-03, -6.718e-05, 0.0, 0.0),
    11: (-10.334, -3.0925e-01, -1.2416e-01, 5.1935e-01, -6.192e-01, 4.4658e-01, -2.1421e-01, 7.0807e-02, -1.6311e-02, 2.5861e-03, -2.6994e-04, 1.6721e-05, -4.6575e-07),
    12: (-3.1348, -3.5191e-01, 3.5726e-01, -2.8133e-01, 1.6964e-01, -7.6851e-02, 2.5497e-02, -6.048e-03, 1.0016e-03, -1.1217e-04, 8.0483e-06, -3.3221e-07, 5.967e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828910B2/embodiment-6")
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
