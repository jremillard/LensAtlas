"""US11460678B2/embodiment-1: wide-angle lens, 7 elements, 1.76 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.76 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.182, 0.714, (1.545, 56.1)),  # 1
    (2.447, 0.912, None),
    (4.581, 0.65, (1.614, 26)),
    (3.847, 0.19, None),
    (INF, -0.041, None),  # 5: stop
    (3.677, 0.966, (1.559, 40.4)),
    (-2.662, -0.02, None),
    (INF, 0.055, None),
    (4.058, 0.754, (1.544, 56)),
    (-2.763, 0.07, None),  # 10
    (-3.316, 0.4, (1.65, 21.8)),
    (3.348, 0.085, None),
    (1.764, 0.971, (1.544, 56)),
    (-5.149, 0.586, None),
    (-100.0, 0.551, (1.686, 18.4)),  # 15
    (3.481, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.375, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-41.621, 5.7789e-02, -2.0067e-02, 5e-03, -8.2572e-04, 8.5396e-05, -4.9854e-06, 1.2705e-07, 0.0, 0.0),
    2: (-0.44779, 2.6379e-01, -3.0518e-01, 6.0794e-01, -7.9443e-01, 6.1346e-01, -2.4815e-01, 3.9504e-02, 0.0, 0.0),
    3: (0.0, -1.1231e-02, -4.5684e-02, 1.0755e-01, -1.8282e-01, 1.0733e-01, -1.503e-02, -2.6932e-03, 0.0, 0.0),
    4: (-3.9997, 1.1498e-01, 9.118e-02, 2.7585e-02, -4.6498e-01, 4.7058e-01, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 7.4412e-02, 1.7819e-01, -4.6635e-01, 7.956e-01, -6.8566e-01, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.237e-01, 3.6063e-01, -2.1675e-01, -6.6711e-01, 1.8309e+00, -1.7884e+00, 6.4408e-01, 0.0, 0.0),
    9: (0.0, -1.1855e-01, 4.2359e-01, -6.6673e-01, 7.154e-01, -5.0904e-01, 2.1927e-01, -4.4194e-02, 0.0, 0.0),
    10: (-83.452, 1.0715e-01, -1.3821e+00, 2.3691e+00, -2.1402e+00, 1.0812e+00, -2.3623e-01, 5.515e-04, 0.0, 0.0),
    11: (1.9974, 6.7481e-01, -3.3316e+00, 8.3417e+00, -1.5963e+01, 2.2661e+01, -2.242e+01, 1.4464e+01, -5.4185e+00, 8.8684e-01),
    12: (-1.0, 4.8775e-03, -6.41e-01, 1.7051e+00, -2.398e+00, 2.0071e+00, -9.9439e-01, 2.7046e-01, -3.1233e-02, 0.0),
    13: (-5.3482, -1.5805e-01, 3.8156e-02, 9.2462e-03, 2.554e-01, -5.4646e-01, 4.8809e-01, -2.2663e-01, 5.4071e-02, -5.2621e-03),
    14: (0.0, -5.5203e-03, 1.6616e-02, -1.702e-01, 2.5703e-01, -1.6074e-01, 3.7163e-02, 4.8231e-03, -3.7349e-03, 4.836e-04),
    15: (0.0, -1.0509e-01, 5.9571e-02, -2.5075e-01, 3.3166e-01, -2.2151e-01, 8.8544e-02, -2.3049e-02, 3.7582e-03, -2.8442e-04),
    16: (0.0, -4.6868e-02, -5.7904e-02, 5.4787e-02, -2.3288e-02, 5.6943e-03, -8.3973e-04, 7.2273e-05, -3.222e-06, 5.3878e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-1")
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
