"""US9606327B2/embodiment-6: wide-angle lens, 6 elements, 1.27 mm, f/2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.27 / 2.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.096, 0.243, (1.514, 56.8)),  # 1
    (4.757, 0.703, None),
    (INF, 0.001, None),  # 3: stop
    (2.733, 0.251, (1.639, 23.5)),
    (1.912, 0.08, None),  # 5
    (11.981, 0.482, (1.544, 55.9)),
    (-1.093, 0.035, None),
    (1.789, 0.61, (1.544, 55.9)),
    (-1.039, 0.214, None),
    (-0.323, 0.251, (1.639, 23.5)),  # 10
    (-0.929, 0.377, None),
    (0.712, 0.304, (1.544, 55.9)),
    (4.484, 0.35, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.133, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 4.6865e-01, -8.7283e-01, 9.9566e-01, -6.3322e-01, 2.1027e-01, -2.8561e-02, 0.0),
    2: (-1.1526, 6.1028e-01, -1.6009e+00, 2.391e+00, -1.1434e+00, 0.0, 0.0, 0.0),
    4: (-3.0646, -6.7556e-01, -9.4885e-01, 1.1943e+01, -8.7196e+01, 0.0, 0.0, 0.0),
    5: (-45.893, -1.3024e-02, -2.1641e+00, 1.2806e+01, -3.4392e+01, 1.0134e+01, 0.0, 0.0),
    6: (-1.0, -1.9315e-01, 3.0471e-01, 6.8472e+00, -2.0699e+01, 1.6489e+01, 0.0, 0.0),
    7: (-0.80257, -7.378e-01, 3.2845e+00, -1.0731e+01, 1.7886e+01, -9.0259e+00, 0.0, 0.0),
    8: (-30.728, 2.2829e-01, -4.9112e-01, -7.3597e-02, -5.9574e-02, 0.0, 0.0, 0.0),
    9: (-0.94703, 9.9629e-01, -2.7344e+00, 3.6892e+00, -2.7094e+00, 7.876e-01, 0.0, 0.0),
    10: (-2.254, 1.2316e+00, -2.7662e+00, 3.8483e+00, -3.0899e+00, 1.5342e+00, -5.7891e-01, 0.0),
    11: (-1.8904, 8.6212e-01, -5.0033e-01, 5.2698e-02, 4.4307e-02, -7.8459e-02, 3.1326e-02, 0.0),
    12: (-17.373, 1.9364e+00, -1.0311e+01, 2.6273e+01, -3.8289e+01, 3.181e+01, -1.407e+01, 2.5677e+00),
    13: (-3.2389, 6.3275e-01, -3.1041e+00, 7.5352e+00, -9.9537e+00, 7.1465e+00, -2.6476e+00, 3.9638e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606327B2/embodiment-6")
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
