"""US11460678B2/embodiment-9: wide-angle lens, 7 elements, 1.95 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.95 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.441, 0.534, (1.545, 56.1)),  # 1
    (1.88, 0.713, None),
    (2.893, 0.985, (1.639, 23.5)),
    (4.409, 0.201, None),
    (INF, -0.061, None),  # 5: stop
    (2.306, 0.55, (1.545, 56.1)),
    (-5.596, -0.026, None),
    (INF, 0.147, None),
    (4.149, 0.606, (1.544, 56)),
    (-2.575, 0.152, None),  # 10
    (-0.886, 0.37, (1.639, 23.5)),
    (-2.72, 0.059, None),
    (1.32, 0.818, (1.544, 56)),
    (5.205, 0.371, None),
    (1.468, 0.48, (1.587, 28.3)),  # 15
    (1.201, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.163, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 8.3624e-02, -4.5392e-02, 1.6406e-02, -3.8365e-03, 5.4922e-04, -4.3437e-05, 1.4593e-06, 0.0, 0.0),
    2: (-1.2635, 1.9196e-01, 1.8596e-03, -1.1302e-01, 1.0877e-01, -2.6519e-02, -3.0844e-03, 0.0, 0.0, 0.0),
    3: (-21.483, 9.0592e-02, -1.033e-01, 8.0821e-02, -1.2753e-02, -2.4079e-02, 7.8978e-03, 0.0, 0.0, 0.0),
    4: (-42.642, 1.4702e-02, 3.8947e-01, -1.9593e+00, 6.621e+00, -1.0808e+01, 6.9253e+00, 0.0, 0.0, 0.0),
    6: (-2.9867, -8.1002e-02, 1.9148e-01, -2.9709e-01, 2.5358e-01, -5.7767e-02, 0.0, 0.0, 0.0, 0.0),
    7: (15.826, -4.9312e-01, 7.9919e-01, -1.4726e+00, 2.4657e+00, -2.6906e+00, 1.3133e+00, 0.0, 0.0, 0.0),
    9: (-14.062, -4.5275e-01, 5.8179e-01, -1.4161e+00, 4.3186e+00, -7.3766e+00, 5.8559e+00, -1.6397e+00, 0.0, 0.0),
    10: (-4.567, 7.291e-02, -1.253e+00, 2.9155e+00, -4.7855e+00, 4.9445e+00, -2.9331e+00, 8.2233e-01, 0.0, 0.0),
    11: (-1.1654, 8.5927e-01, -3.1042e+00, 7.0813e+00, -1.0394e+01, 8.2589e+00, -2.8256e+00, 1.9196e-01, 0.0, 0.0),
    12: (-30.746, -2.5718e-02, -3.6557e-01, 1.3628e+00, -2.0616e+00, 1.6768e+00, -7.4623e-01, 1.6783e-01, -1.4501e-02, 0.0),
    13: (-0.62972, -4.7048e-01, 6.0212e-01, -6.88e-01, 5.9392e-01, -3.6764e-01, 1.5349e-01, -4.0473e-02, 6.0556e-03, -3.924e-04),
    14: (-10.759, -1.4068e-01, 1.618e-01, -1.5141e-01, 1.1193e-01, -5.7009e-02, 1.8322e-02, -3.5225e-03, 3.6773e-04, -1.5934e-05),
    15: (-0.85363, -3.9544e-01, 1.3427e-01, 6.1268e-02, -1.2145e-01, 8.0899e-02, -2.9458e-02, 6.0848e-03, -6.6422e-04, 2.965e-05),
    16: (-1.0354, -3.8378e-01, 2.641e-01, -1.3694e-01, 5.0114e-02, -1.2784e-02, 2.232e-03, -2.5547e-04, 1.7306e-05, -5.2452e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-9")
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
