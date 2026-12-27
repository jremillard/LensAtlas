"""US9958645B2/embodiment-1: miniature camera lens, 6 elements, 3.79 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.235, None),  # 1: stop
    (1.485, 0.472, (1.544, 56)),
    (18.408, 0.05, None),
    (14.539, 0.23, (1.614, 25.6)),
    (2.419, 0.276, None),  # 5
    (INF, -0.035, None),
    (4.168, 0.36, (1.544, 56)),
    (11.507, 0.49, None),
    (-13.826, 0.3, (1.583, 30.2)),
    (-43.791, 0.063, None),  # 10
    (2.638, 0.429, (1.544, 56)),
    (2.277, 0.258, None),
    (1.371, 0.541, (1.56, 45)),
    (1.204, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.346, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.53695, 7.6282e-03, -8.9622e-03, 5.6135e-02, -2.8923e-01, 3.8355e-01, -2.6006e-01, 0.0),
    3: (90.0, -2.2807e-01, 7.0956e-01, -1.3437e+00, 1.3738e+00, -9.1497e-01, 2.7222e-01, 0.0),
    4: (90.0, -2.9749e-01, 1.2344e+00, -2.5331e+00, 3.2861e+00, -2.543e+00, 8.9437e-01, 0.0),
    5: (0.9953, -1.4778e-01, 6.8924e-01, -1.2979e+00, 1.6045e+00, -9.4434e-01, 1.7056e-01, 0.0),
    7: (-88.464, 3.331e-02, -3.405e-01, 9.6768e-01, -1.7668e+00, 1.752e+00, -6.3185e-01, 0.0),
    8: (-62.533, -7.118e-02, 4.3696e-02, -3.0378e-01, 7.0739e-01, -8.9737e-01, 5.9159e-01, 0.0),
    9: (6.1779, -5.5811e-02, 2.9374e-01, -5.9229e-01, 5.3693e-01, -2.5762e-01, 4.7933e-02, 0.0),
    10: (-6.9501, -8.609e-02, 2.3757e-01, -3.6011e-01, 2.6646e-01, -1.0325e-01, 2.0344e-02, -1.6519e-03),
    11: (-0.1999, -6.8754e-03, -8.6616e-02, 3.4879e-02, -3.0795e-02, 2.4379e-02, -7.8685e-03, 8.7347e-04),
    12: (-28.852, 1.0027e-01, -7.6371e-02, -1.7364e-02, 3.2676e-02, -1.4691e-02, 2.947e-03, -2.2058e-04),
    13: (-4.5174, -3.5462e-01, 3.1669e-01, -1.9589e-01, 6.9339e-02, -1.3387e-02, 1.3279e-03, -5.3261e-05),
    14: (-1.441, -3.7424e-01, 2.6097e-01, -1.2747e-01, 3.7556e-02, -6.3029e-03, 5.5506e-04, -1.9884e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958645B2/embodiment-1")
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
