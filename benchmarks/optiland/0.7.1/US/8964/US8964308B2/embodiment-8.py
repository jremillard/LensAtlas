"""US8964308B2/embodiment-8: miniature camera lens, 5 elements, 3.6 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.6 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.059, None),  # 1: stop
    (9.275, 0.725, (1.544, 55.9)),
    (-1.475, 0.161, None),
    (-88.246, 0.23, (1.65, 21.4)),
    (2.726, 0.606, None),  # 5
    (-4.805, 0.336, (1.544, 55.9)),
    (-2.207, 0.299, None),
    (-0.842, 0.28, (1.65, 21.4)),
    (-1.074, 0.244, None),
    (1.257, 0.774, (1.535, 56.3)),  # 10
    (1.01, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-121.68, -9.5857e-02, -9.8958e-02, 3.3906e-02, -1.8083e-01, 1.448e-01, -1.3863e-01, 0.0),
    3: (-5.5603, -2.024e-01, 5.3936e-02, -2.8488e-02, -4.9159e-02, 3.1936e-02, -1.6681e-02, 0.0),
    4: (-70.0, -9.1497e-02, 1.0485e-01, 1.8562e-02, -8.6325e-02, 7.1649e-02, -1.953e-02, 0.0),
    5: (-21.614, -3.4937e-02, -3.6002e-02, 1.51e-01, -2.3386e-01, 1.7714e-01, -4.9026e-02, 0.0),
    6: (2.5456, -8.4214e-02, -3.1043e-02, -2.315e-02, -9.2492e-03, 1.1786e-02, 6.4189e-02, -3.6022e-02),
    7: (0.99587, -2.1545e-02, -4.5346e-02, 1.6013e-02, 2.9007e-02, -4.0996e-03, -1.054e-03, -1.365e-03),
    8: (-3.7273, -7.0893e-02, -3.1656e-02, 1.1936e-01, -4.5932e-02, -5.8174e-03, 2.5209e-03, -1.2539e-04),
    9: (-0.67294, 1.3927e-01, -4.4925e-02, 1.8851e-02, 9.8061e-03, -2.4598e-03, -2.3296e-03, 6.9976e-04),
    10: (-6.9501, -9.7446e-02, 5.8478e-02, -4.4276e-02, 2.1311e-02, -5.7668e-03, 8.3599e-04, -5.1704e-05),
    11: (-4.4237, -4.8431e-02, 1.9535e-02, -8.3297e-03, 2.2992e-03, -3.7937e-04, 3.4229e-05, -1.3239e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-8")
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
