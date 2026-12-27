"""US9606328B2/embodiment-1: miniature camera lens, 7 elements, 4.28 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.28 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.222, None),  # 1: stop
    (2.001, 0.435, (1.544, 55.9)),
    (2.901, 0.052, None),
    (2.225, 0.3, (1.544, 55.9)),
    (6.371, 0.069, None),  # 5
    (18.095, 0.24, (1.639, 23.5)),
    (3.695, 0.21, None),
    (7.946, 0.506, (1.544, 55.9)),
    (-6.35, 0.227, None),
    (-1.891, 0.3, (1.639, 23.5)),  # 10
    (-2.89, 0.28, None),
    (2.599, 0.594, (1.544, 55.9)),
    (4.168, 0.481, None),
    (2.716, 0.707, (1.544, 55.9)),
    (1.512, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.59908, -5.7862e-03, 1.394e-02, -9.3242e-03, -4.9626e-03, 1.0752e-02, -1.1043e-02, 0.0),
    3: (-30.097, -9.1706e-02, 8.5755e-02, -7.3114e-02, 4.3889e-02, -3.0365e-02, -4.6505e-03, 0.0),
    4: (-11.452, -1.0524e-01, 1.0253e-01, -8.7447e-02, 5.0767e-02, -2.7637e-02, -1.4122e-02, 0.0),
    5: (20.535, 4.6961e-04, -7.8872e-02, 6.4673e-02, -9.5782e-02, 8.0208e-02, -3.0362e-02, 0.0),
    6: (-59.339, 5.493e-03, -2.7424e-02, -2.7639e-02, -3.2934e-03, 6.5789e-02, -3.102e-02, 0.0),
    7: (-7.9615, -1.8289e-03, -5.9409e-03, -4.2299e-03, 1.1438e-02, 2.1222e-05, 0.0, 0.0),
    8: (-90.0, -2.0934e-02, -9.9628e-03, -2.8477e-03, 4.4138e-04, 1.0473e-03, 0.0, 0.0),
    9: (14.243, -3.553e-02, 2.3273e-02, -1.8072e-02, -1.4066e-02, 1.8155e-02, -8.7767e-03, 1.1131e-03),
    10: (0.82179, 1.6292e-02, 7.8686e-02, -7.9015e-02, 4.0536e-02, -1.1532e-02, 1.0754e-03, 0.0),
    11: (-2.0625, -7.1984e-02, 7.881e-02, -5.4664e-02, 2.3319e-02, -5.194e-03, 8.8086e-04, 0.0),
    12: (-8.3233, -2.4433e-02, 8.9643e-03, -1.6391e-02, 8.3198e-03, -2.6273e-03, 3.4067e-04, 0.0),
    13: (-4.7309, -1.7888e-02, 5.0084e-03, -4.6391e-03, 1.2156e-03, -1.1494e-04, 3.0094e-06, 0.0),
    14: (-2.41, -1.8057e-01, 5.5651e-02, -1.0363e-02, 1.4681e-03, -1.5026e-04, 9.3145e-06, -2.717e-07),
    15: (-3.3664, -1.0849e-01, 4.4434e-02, -1.3274e-02, 2.4801e-03, -2.77e-04, 1.6704e-05, -4.1573e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606328B2/embodiment-1")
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
