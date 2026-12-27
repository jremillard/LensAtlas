"""US9448385B2/embodiment-9: miniature camera lens, 6 elements, 3.91 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.277, None),  # 1: stop
    (1.493, 0.479, (1.544, 55.9)),
    (12.347, 0.09, None),
    (-6.695, 0.235, (1.607, 26.6)),
    (10.538, 0.357, None),  # 5
    (3.917, 0.311, (1.583, 30.2)),
    (2.585, 0.21, None),
    (83.333, 0.742, (1.544, 55.9)),
    (-2.009, 0.358, None),
    (6.442, 0.354, (1.633, 23.4)),  # 10
    (3.672, 0.544, None),
    (-8.818, 0.4, (1.535, 55.7)),
    (2.983, 0.3, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.247, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1477, -1.5325e-02, 7.8694e-02, -2.4302e-01, 3.289e-01, -1.9405e-01, 0.0, 0.0),
    3: (13.433, -4.3799e-02, -1.4478e-01, 6.8445e-01, -1.1024e+00, 8.0414e-01, -2.3146e-01, 0.0),
    4: (-59.739, -3.0456e-02, -7.7719e-03, 7.1369e-01, -1.4779e+00, 1.289e+00, -3.814e-01, 0.0),
    5: (33.474, 1.7778e-02, 8.8082e-02, 2.0501e-01, -4.8811e-01, 3.5676e-01, 7.822e-04, 0.0),
    6: (-33.645, -2.9562e-01, 5.3532e-01, -2.5669e+00, 6.8118e+00, -1.0414e+01, 8.2898e+00, -2.6002e+00),
    7: (-9.7398, -1.8707e-01, 2.4762e-01, -8.6361e-01, 1.6646e+00, -1.8457e+00, 1.0625e+00, -2.3561e-01),
    8: (-60.0, 1.7382e-02, 8.1688e-02, -1.0614e-01, 4.789e-02, -7.4604e-03, 0.0, 0.0),
    9: (-1.061, 2.1469e-02, -3.8834e-03, 5.1132e-03, 5.5093e-02, -5.4962e-02, 1.893e-02, -2.2901e-03),
    10: (-4.7989, -1.1068e-01, 4.463e-02, -3.2435e-02, 7.283e-03, -3.0909e-04, 0.0, 0.0),
    11: (-50.293, -5.6704e-02, -4.0056e-03, 8.9877e-03, -1.0115e-02, 4.5519e-03, -8.7064e-04, 6.328e-05),
    12: (-3.8905, -3.0716e-01, 1.6785e-01, -5.7073e-02, 1.5238e-02, -2.7835e-03, 2.9442e-04, -1.4911e-05),
    13: (-8.5047, -1.7772e-01, 9.5047e-02, -4.0463e-02, 1.2562e-02, -2.471e-03, 2.6598e-04, -1.1842e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448385B2/embodiment-9")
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
