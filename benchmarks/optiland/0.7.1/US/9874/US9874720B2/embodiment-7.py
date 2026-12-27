"""US9874720B2/embodiment-7: miniature camera lens, 5 elements, 4.28 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.28 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.566, 0.595, (1.544, 55.9)),  # 1
    (-90.733, 0.002, None),
    (INF, 0.04, None),  # 3: stop
    (-114.78, 0.245, (1.639, 23.5)),
    (3.692, 0.347, None),  # 5
    (97.739, 0.425, (1.639, 23.5)),
    (-28.71, 0.593, None),
    (5.042, 0.458, (1.639, 23.5)),
    (2.913, 0.314, None),
    (1.929, 0.809, (1.544, 55.9)),  # 10
    (1.675, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.3259, 1.0545e-01, -5.2389e-02, 9.154e-02, -1.8423e-01, 1.6136e-01, -5.1759e-02, -1.0472e-02),
    2: (-90.0, -1.7243e-01, 4.1323e-01, -4.1649e-01, 3.014e-01, -4.746e-01, 5.7776e-01, -2.6979e-01),
    4: (-90.0, -2.1888e-01, 6.2855e-01, -4.035e-01, -7.7626e-01, 2.0824e+00, -1.9367e+00, 6.6968e-01),
    5: (-32.984, -4.1211e-02, 3.932e-01, -1.1232e+00, 2.8071e+00, -4.6165e+00, 4.1896e+00, -1.5715e+00),
    6: (89.864, -1.6732e-01, 1.5354e-01, -5.5628e-01, 1.4735e+00, -2.3056e+00, 2.0069e+00, -7.2635e-01),
    7: (-26.176, -1.224e-01, 3.4599e-02, 2.7087e-02, -9.2145e-02, 1.4832e-01, -9.0621e-02, 2.6153e-02),
    8: (-90.0, -3.5331e-02, 9.1346e-03, -1.0518e-01, 1.1676e-01, -6.5693e-02, 1.6391e-02, -1.1273e-03),
    9: (-73.862, 7.8637e-04, -3.2783e-02, 8.1468e-03, 2.6828e-03, -2.3517e-03, 6.2468e-04, -5.9896e-05),
    10: (-22.539, -8.285e-02, 3.3239e-03, 7.1674e-03, -1.7762e-03, 1.3682e-04, 2.8413e-06, -6.4e-07),
    11: (-9.4754, -4.4571e-02, 9.3277e-03, -3.2288e-03, 8.0066e-04, -1.2446e-04, 1.0987e-05, -4.0222e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874720B2/embodiment-7")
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
