"""US9277152B2/embodiment-7: miniature camera lens, 6 elements, 3.66 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.149, None),  # 1: stop
    (1.933, 0.376, (1.544, 55.9)),
    (2.723, 0.1, None),
    (1.278, 0.286, (1.535, 56.3)),
    (1.668, 0.194, None),  # 5
    (8.755, 0.484, (1.544, 55.9)),
    (-3.616, 0.088, None),
    (-1.738, 0.572, (1.632, 23.4)),
    (-3.771, 0.241, None),
    (6.803, 0.348, (1.544, 55.9)),  # 10
    (3.942, 0.05, None),
    (1.678, 0.995, (1.535, 55.7)),
    (1.541, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.348, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.1737, 9.4005e-02, 1.0564e-01, -4.4882e-01, 6.2072e-01, -3.5856e-01, 0.0, 0.0),
    3: (0.83939, -4.1522e-01, 1.0368e+00, -2.0063e+00, 2.0284e+00, -9.1734e-01, 0.0, 0.0),
    4: (-0.26559, -5.2757e-01, 9.2669e-01, -1.7029e+00, 1.6718e+00, -1.0763e+00, 2.421e-01, 0.0),
    5: (1.6108, -3.0377e-01, 2.4474e-02, 1.8196e-01, -7.7985e-01, 6.407e-01, -2.0088e-01, 0.0),
    6: (-10.0, -1.5585e-01, -7.7138e-02, 1.405e-01, 1.8712e-02, -1.6464e-01, 1.1954e-01, 0.0),
    7: (3.0, -2.4621e-01, -4.1437e-02, 2.184e-01, -1.3231e-01, -1.9582e-02, 7.2575e-02, 0.0),
    8: (-0.44692, -1.3907e-01, 6.162e-02, 3.9081e-01, -8.0759e-01, 6.2439e-01, -1.473e-01, 0.0),
    9: (-10.0, -1.41e-01, 2.745e-01, -2.3249e-01, 1.153e-01, -3.2106e-02, 8.7458e-03, 0.0),
    10: (-10.0, 8.0163e-02, -2.1557e-01, 1.4021e-01, -4.7159e-02, -6.8922e-03, 6.2297e-03, 0.0),
    11: (-10.0, 1.4994e-01, -3.2984e-01, 3.0099e-01, -1.7283e-01, 6.0644e-02, -1.1465e-02, 8.7955e-04),
    12: (-4.2816, -1.6002e-01, 3.0103e-02, 1.806e-02, -1.0316e-02, 2.2278e-03, -2.1312e-04, 3.9765e-06),
    13: (-0.93609, -2.0706e-01, 1.0031e-01, -4.2569e-02, 1.286e-02, -2.4269e-03, 2.5022e-04, -1.0714e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9277152B2/embodiment-7")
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
