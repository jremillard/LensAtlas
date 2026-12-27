"""US11662551B2/embodiment-14: miniature camera lens, 4 elements, 3.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.843, 0.971, (1.66, 20.4)),  # 1
    (4.628, 0.22, None),
    (INF, 0.453, None),  # 3: stop
    (-5.279, 0.26, (1.66, 20.4)),
    (33.444, -0.142, None),  # 5
    (INF, 0.285, None),
    (124.931, 0.735, (1.66, 20.4)),
    (-3.499, 0.547, None),
    (1.696, 0.56, (1.614, 26)),
    (1.249, 0.5, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, -1.6993e-02, 7.1556e-02, -1.3981e-01, 1.595e-01, -1.0183e-01, 3.4098e-02, -4.6358e-03, 0.0, 0.0),
    2: (-99.985, 1.2279e-01, -1.9279e-01, 3.0551e-01, -3.6446e-01, 2.8046e-01, -1.2091e-01, 2.1526e-02, 0.0, 0.0),
    4: (-1.0, -1.278e-01, -4.4407e-03, 5.0629e-01, -1.8511e+00, 3.0883e+00, -2.7241e+00, 1.2335e+00, -2.2514e-01, 0.0),
    5: (-1.0, -2.2156e-01, 5.0114e-01, -1.2204e+00, 1.8988e+00, -1.9996e+00, 1.3858e+00, -5.5537e-01, 9.609e-02, 0.0),
    7: (89.0, -1.4712e-01, 2.3579e-01, -6.9822e-01, 1.7431e+00, -3.261e+00, 3.8101e+00, -2.5919e+00, 9.4793e-01, -1.4531e-01),
    8: (-56.499, -3.4011e-01, 5.7713e-01, -9.9035e-01, 1.2989e+00, -1.1742e+00, 6.8732e-01, -2.4379e-01, 4.7331e-02, -3.8599e-03),
    9: (-2.0, -3.6379e-01, 1.9036e-01, -9.1889e-02, 4.04e-02, -1.2562e-02, 2.5008e-03, -3.041e-04, 2.0665e-05, -6.0384e-07),
    10: (-2.0, -3.2123e-01, 1.8009e-01, -8.4807e-02, 2.9238e-02, -7.1024e-03, 1.1829e-03, -1.2878e-04, 8.2821e-06, -2.3877e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11662551B2/embodiment-14")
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
