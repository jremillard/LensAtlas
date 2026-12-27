"""US9207435B2/embodiment-2: miniature camera lens, 5 elements, 3.34 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.34 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.272, None),  # 1: stop
    (1.323, 0.505, (1.544, 55.9)),
    (8.752, 0.069, None),
    (-36.685, 0.207, (1.65, 21.4)),
    (5.057, 0.334, None),  # 5
    (9.479, 0.319, (1.544, 55.9)),
    (97.044, 0.494, None),
    (99.149, 0.365, (1.65, 21.4)),
    (9.841, 0.1, None),
    (1.796, 0.935, (1.544, 55.9)),  # 10
    (1.324, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.012278, -2.3249e-02, 1.189e-01, -3.8123e-01, 5.255e-01, -4.0021e-01, 5.5307e-03, 0.0),
    3: (-1.0, -6.7598e-02, -2.6739e-01, 1.1688e+00, -2.2619e+00, 2.002e+00, -6.9293e-01, 0.0),
    4: (3.9434, -7.0414e-02, 5.5379e-02, 7.5061e-01, -1.8221e+00, 1.9956e+00, -7.4102e-01, 0.0),
    5: (-7.0243, 1.3522e-02, 2.1564e-01, -1.0965e-02, 8.2631e-02, -2.8567e-01, 4.7316e-01, 0.0),
    6: (4.9145, -1.6297e-01, -2.3462e-01, -1.205e-01, 3.1392e+00, -8.9885e+00, 1.0316e+01, -4.1666e+00),
    7: (-1.0, -1.2037e-01, -3.0435e-02, -8.7496e-01, 2.9962e+00, -4.5265e+00, 3.3185e+00, -9.0979e-01),
    8: (-1.0, 3.5376e-01, -7.3442e-01, 7.8973e-01, -6.0282e-01, 2.6201e-01, -6.0729e-02, 6.8869e-03),
    9: (-1.0, 1.3602e-01, -2.0133e-01, 1.1783e-01, -5.8386e-02, 2.0957e-02, -4.172e-03, 3.3653e-04),
    10: (-1.6052, -3.9726e-01, 2.5479e-01, -1.01e-01, 2.6111e-02, -4.1722e-03, 3.7605e-04, -1.5041e-05),
    11: (-3.4721, -1.6768e-01, 1.0858e-01, -5.4354e-02, 1.7591e-02, -3.3643e-03, 3.4123e-04, -1.4034e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207435B2/embodiment-2")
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
