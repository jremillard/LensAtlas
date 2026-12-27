"""US9588318B2/embodiment-3: miniature camera lens, 6 elements, 4.63 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.63 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.409, None),  # 1: stop
    (1.749, 0.65, (1.544, 55.9)),
    (7.891, 0.051, None),
    (4.545, 0.25, (1.639, 23.5)),
    (2.393, 0.288, None),  # 5
    (6.844, 0.606, (1.544, 55.9)),
    (-123.739, 0.616, None),
    (-30.61, 0.421, (1.639, 23.5)),
    (9.845, 0.042, None),
    (3.632, 0.415, (1.639, 23.5)),  # 10
    (4.942, 0.361, None),
    (2.587, 0.713, (1.544, 55.9)),
    (1.743, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.298, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.42156, -5.8099e-03, -2.6125e-02, 8.1476e-02, -1.359e-01, 1.0381e-01, -3.143e-02, 0.0),
    3: (-68.627, -1.4091e-01, 3.9669e-01, -6.3693e-01, 6.3512e-01, -3.5624e-01, 7.9618e-02, 0.0),
    4: (-27.372, -2.0931e-01, 5.4828e-01, -8.7675e-01, 9.0644e-01, -5.312e-01, 1.2834e-01, 0.0),
    5: (-19.139, 5.1235e-02, 2.5873e-02, -6.2311e-02, 1.0984e-01, -9.0529e-02, 3.3449e-02, 0.0),
    6: (-1.0, -4.4338e-02, 6.0516e-02, -1.8137e-01, 3.2491e-01, -3.386e-01, 1.8701e-01, -3.9018e-02),
    7: (5.0, -2.0157e-02, -2.7084e-02, 9.4531e-02, -2.0009e-01, 2.1056e-01, -1.1e-01, 2.3616e-02),
    8: (-10.0, -3.9709e-02, 3.3025e-02, -1.2893e-02, -3.9145e-02, 3.3207e-02, -9.0943e-03, 0.0),
    9: (-7.8321, 6.7092e-03, -5.3314e-02, 3.4781e-02, -1.4608e-02, 3.2142e-03, -2.7166e-04, 0.0),
    10: (-22.872, 1.2998e-01, -1.7183e-01, 9.4694e-02, -3.2299e-02, 5.7448e-03, -3.9277e-04, 0.0),
    11: (-90.0, 7.8341e-02, -8.3004e-02, 3.2544e-02, -7.7587e-03, 9.8926e-04, -4.9367e-05, 0.0),
    12: (-1.7951, -1.9285e-01, 4.7426e-02, -4.3032e-03, -6.0407e-06, 2.3004e-05, -7.2853e-07, -2.2981e-08),
    13: (-2.6545, -1.2852e-01, 4.4352e-02, -1.1993e-02, 2.1964e-03, -2.4505e-04, 1.4931e-05, -3.7843e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-3")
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
