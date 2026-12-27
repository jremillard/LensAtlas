"""US12782688B2/embodiment-7: wide-angle lens, 9 elements, 6.66 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 6.66 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (-22.7143, 0.7, (1.497, 81.6)),  # 1
    (5.7332, 1.548, None),
    (INF, 0.465, None),
    (-21.7824, 2.779, (1.656, 21.3)),
    (-11.6668, -0.474, None),  # 5
    (INF, 2.304, None),  # 6: stop
    (50.0, 0.8, (1.808, 22.7)),
    (8.679, 0.005, (1.55, 43.9)),
    (8.679, 2.296, (1.804, 46.6)),
    (-34.731, -0.281, None),  # 10
    (INF, 0.484, None),
    (44.64, 2.146, (1.804, 46.6)),
    (-13.1276, 0.05, None),
    (24.1885, 2.964, (1.544, 55.9)),
    (-12.5, 0.4, None),  # 15
    (-13.5337, 1.096, (1.65, 21.8)),
    (13.0477, 2.805, None),
    (5.5962, 1.732, (1.562, 44.6)),
    (8.4762, 1.041, None),
    (INF, 0.9, (1.517, 64.2)),  # 20
    (INF, 2.239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-81.5181, 3.357e-04, -5.373e-05, 5.31e-06, -2.553e-07, 4.716e-09, 0.0, 0.0),
    2: (0.024056, 1.186e-03, -1.105e-04, -1.754e-07, 1.324e-06, -1.307e-07, 0.0, 0.0),
    4: (46.4378, -7.166e-04, -3.113e-04, 1.383e-04, -3.709e-05, 5.795e-06, -4.919e-07, 1.753e-08),
    5: (8.97333, -4.405e-04, 2.957e-04, -1.201e-04, 2.978e-05, -4.087e-06, 2.928e-07, -8.377e-09),
    7: (-95.0, -6.267e-06, -4.053e-06, 3.233e-07, -2.963e-09, -4.413e-10, 0.0, 0.0),
    8: (0.769531, -6.219e-04, 3.186e-05, -4.903e-06, 3.392e-07, -8.211e-09, 0.0, 0.0),
    9: (0.769531, -6.219e-04, 3.186e-05, -4.903e-06, 3.392e-07, -8.211e-09, 0.0, 0.0),
    10: (-10.5533, 1.845e-04, -4.975e-05, 3.338e-06, -4.862e-08, -5.974e-10, 0.0, 0.0),
    12: (-5.17479, 3.195e-04, -6.333e-05, 3.916e-06, -9.297e-08, 6.84e-10, 0.0, 0.0),
    13: (-0.307744, -8.956e-05, 1.212e-05, -9.042e-08, -2.916e-08, 7.807e-10, 0.0, 0.0),
    14: (10.2894, -5.866e-04, 5.395e-06, 2.28e-06, -1.345e-07, 2.048e-09, 0.0, 0.0),
    15: (2.74393, -3.777e-05, -4.725e-06, -1.193e-06, 1.963e-07, -8.378e-09, 1.15e-10, 0.0),
    16: (2.31934, -1.569e-03, 4.072e-04, -4.282e-05, 2.335e-06, -6.534e-08, 7.438e-10, 0.0),
    17: (2.61518, -3.661e-03, 5.5e-04, -4.805e-05, 2.341e-06, -6.141e-08, 6.73e-10, 0.0),
    18: (-4.75, -8.291e-04, -1.293e-04, 4.333e-06, 1.58e-07, -3.089e-08, 1.182e-09, -1.517e-11),
    19: (-12.8663, -2.057e-05, -2.901e-04, 2.398e-05, -1.33e-06, 4.412e-08, -8.034e-10, 6.331e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 5: 9, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782688B2/embodiment-7")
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
