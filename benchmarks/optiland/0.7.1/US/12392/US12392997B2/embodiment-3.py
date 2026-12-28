"""US12392997B2/embodiment-3: miniature camera lens, 6 elements, 3.66 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.66 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.153, None),  # 1: stop
    (1.592, 0.673, (1.546, 56.14)),
    (10.272, 0.052, None),
    (10.888, 0.294, (1.546, 56.14)),
    (9.693, 0.105, None),  # 5
    (-11.954, 0.262, (1.666, 20.37)),
    (-38.826, 0.235, None),
    (-71.823, 0.335, (1.645, 23.54)),
    (4.854, 0.212, None),
    (2.924, 0.714, (1.546, 56.14)),  # 10
    (-2.922, 0.322, None),
    (112.513, 0.332, (1.546, 56.14)),
    (1.307, 0.301, None),
    (INF, 0.21, (1.518, 64.17)),
    (INF, 0.399, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.4978, 1.2371e-01, -3.2929e-02, -1.6451e-01, 6.4984e-01, -1.3752e+00, 1.5923e+00, -7.864e-01, 0.0, 0.0),
    3: (-34.503, 3.9205e-02, -5.076e-01, 3.2833e+00, -1.2062e+01, 2.6615e+01, -3.7705e+01, 3.5321e+01, -2.0334e+01, 5.3735e+00),
    4: (-17.992, 3.7243e-02, -3.4734e-01, 6.6264e-01, 6.7989e+00, -4.7885e+01, 1.3409e+02, -1.9561e+02, 1.4749e+02, -4.5559e+01),
    5: (-50.0, -1.0998e-01, -1.6074e-01, -2.0223e+00, 1.4063e+01, -4.5003e+01, 7.9591e+01, -7.2771e+01, 2.6641e+01, 0.0),
    6: (24.038, -3.2525e-02, -4.4954e-01, -1.7538e-01, 5.6424e+00, -1.9002e+01, 3.4661e+01, -3.2986e+01, 1.2447e+01, 0.0),
    7: (30.0, 1.1624e-01, -3.1284e-01, 7.1762e-01, -6.1903e-01, 3.082e-01, -8.0246e-02, 0.0, 0.0, 0.0),
    8: (50.0, -1.1661e-01, 3.565e-01, -1.7225e+00, 6.6102e+00, -1.6691e+01, 2.6529e+01, -2.5781e+01, 1.399e+01, -3.2543e+00),
    9: (-32.271, -2.1245e-01, 1.3812e-01, 1.4935e-01, -5.9366e-01, 9.1414e-01, -8.3435e-01, 4.5479e-01, -1.3556e-01, 1.6935e-02),
    10: (-10.343, -8.168e-03, -2.174e-01, 4.9639e-01, -6.9442e-01, 6.177e-01, -3.5274e-01, 1.2244e-01, -2.3083e-02, 1.7951e-03),
    11: (-37.734, 2.1417e-02, -6.126e-02, 6.1822e-02, -1.6543e-02, -1.182e-02, 1.0028e-02, -3.055e-03, 4.3515e-04, -2.4154e-05),
    12: (-40.0, -3.5847e-01, 1.8475e-01, -2.1902e-02, -8.2219e-03, 2.553e-03, -3.5306e-05, -7.456e-05, 1.1111e-05, -5.1714e-07),
    13: (-7.2234, -2.0972e-01, 1.5782e-01, -8.9237e-02, 3.7445e-02, -1.1354e-02, 2.3301e-03, -3.0019e-04, 2.1739e-05, -6.7383e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12392997B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
