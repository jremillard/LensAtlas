"""US9977224B2/embodiment-1: miniature camera lens, 6 elements, 5.82 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.82 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.245, 1.8, (1.535, 55.8)),  # 1
    (-5.337, 0.132, None),
    (INF, 0.033, None),  # 3: stop
    (-3.289, 0.217, (1.671, 19.5)),
    (-7.072, 0.032, None),  # 5
    (7.61, 0.428, (1.535, 55.8)),
    (3.552, 0.986, None),
    (62.858, 0.332, (1.639, 23.3)),
    (16.358, 0.096, None),
    (-8.725, 0.403, (1.515, 56.5)),  # 10
    (10.513, 0.05, None),
    (5.132, 1.0, (1.639, 23.3)),
    (5.885, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.383, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3122, 1.2002e-02, -1.7371e-03, 1.1928e-03, -2.8788e-04, 5.367e-06, 0.0, 0.0),
    2: (5.6214, 8.9744e-02, -5.4131e-02, 1.9192e-02, -3.6228e-03, 2.9533e-04, 0.0, 0.0),
    4: (-10.391, 2.44e-01, -2.0886e-01, 9.5009e-02, -2.0596e-02, 1.7734e-03, 0.0, 0.0),
    5: (19.173, 3.6588e-01, -2.2793e-01, 2.486e-02, 3.7796e-02, -9.241e-03, 0.0, 0.0),
    6: (-35.791, 1.9174e-01, -5.7826e-02, -8.237e-02, 7.4505e-02, -1.5771e-02, -1.3313e-04, 0.0),
    7: (-22.39, 4.6182e-02, 1.8916e-02, -4.7889e-02, 2.8109e-02, -6.6234e-03, 0.0, 0.0),
    8: (-90.0, -1.3626e-01, 1.0408e-01, -1.6734e-01, 1.4673e-01, -8.8781e-02, 2.2879e-02, 0.0),
    9: (70.391, -2.9257e-01, 3.1066e-01, -3.3447e-01, 2.5471e-01, -1.1315e-01, 2.1227e-02, 0.0),
    10: (-0.21724, -1.9601e-01, 2.285e-01, -2.2493e-01, 1.7462e-01, -7.783e-02, 1.355e-02, 0.0),
    11: (-13.995, -3.2794e-02, 1.0855e-02, 3.3426e-03, -6.4941e-03, 2.2008e-03, -2.5089e-04, 0.0),
    12: (-26.841, -5.29e-02, -2.2307e-02, 5.0558e-02, -3.4376e-02, 1.1692e-02, -1.9832e-03, 1.3293e-04),
    13: (4.9107, -5.2188e-02, 3.7723e-03, 1.2067e-03, -8.2835e-04, 1.7078e-04, -1.1495e-05, -2.0067e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977224B2/embodiment-1")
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
