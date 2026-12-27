"""US12416790B2/embodiment-3: wide-angle lens, 5 elements, 2.8 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.8 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.066, None),  # 1: stop
    (1.2727, 0.388, (1.545, 56.1)),
    (4.5425, 0.122, None),
    (-11.605, 0.19, (1.66, 20.4)),
    (33.0453, 0.072, None),  # 5
    (INF, 0.105, None),
    (-36.3099, 0.272, (1.544, 56)),
    (-8.5317, 0.46, None),
    (7.4655, 0.387, (1.66, 20.4)),
    (10.3893, 0.121, None),  # 10
    (0.8209, 0.386, (1.544, 56)),
    (0.6462, 0.396, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.982627, 2.34176746e-02, 1.95854282e-01, -1.60143132e+00, 5.5195377e+00, -1.30851087e+01, 1.30206497e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-25.6935, -1.07862403e-01, -2.453182e-01, -1.62118284e-01, -1.531385e+00, 3.19738841e+00, 5.73532842e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -1.73014438e-01, 1.77741055e+00, -2.82995171e+01, 2.5189025e+02, -1.34056037e+03, 4.35338416e+03, -8.38714906e+03, 8.87606069e+03, -3.99580389e+03, 0.0, 0.0, 0.0, 0.0),
    5: (90.0, -7.0478804e-02, 7.66178837e-01, -4.35971428e+00, 2.26733351e+01, -6.70072779e+01, 1.0525035e+02, -6.39863303e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-90.0, -2.71562261e-01, -1.0383197e+00, 1.00547699e+01, -5.1774166e+01, 1.59081055e+02, -2.91141306e+02, 2.91154164e+02, -1.1866724e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (62.039, -1.92144676e-01, -1.10133825e+00, 6.26404191e+00, -2.19432428e+01, 4.97227406e+01, -6.98181995e+01, 5.5605657e+01, -1.84983029e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-19.2842, 3.8753012e-01, -1.52075698e+00, 4.30667452e+00, -9.99616568e+00, 1.56631676e+01, -1.60779859e+01, 1.04520012e+01, -4.08076193e+00, 8.65968155e-01, -7.64436867e-02, 0.0, 0.0, 0.0),
    10: (4.10365, -1.50979405e-01, 9.91100679e-01, -2.5604591e+00, 3.54034177e+00, -3.15422307e+00, 1.89775953e+00, -7.77141904e-01, 2.1403524e-01, -3.8061819e-02, 3.95331434e-03, -1.81973916e-04, 0.0, 0.0),
    11: (-4.27242, -7.80211678e-01, 1.10740781e+00, -1.51232066e+00, 1.68361209e+00, -1.3015357e+00, 6.84368642e-01, -2.47600828e-01, 6.19217982e-02, -1.05554534e-02, 1.17405083e-03, -7.69642584e-05, 2.25770976e-06, 0.0),
    12: (-3.03518, -5.3626838e-01, 7.80701571e-01, -9.97113546e-01, 1.01800951e+00, -7.92217035e-01, 4.59941388e-01, -1.95832484e-01, 6.0163962e-02, -1.30833462e-02, 1.95483351e-03, -1.90271677e-04, 1.08379644e-05, -2.73562329e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12416790B2/embodiment-3")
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
