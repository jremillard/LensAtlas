"""US8817385B2/embodiment-7: miniature camera lens, 5 elements, 3.29 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.29 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.223, None),  # 1: stop
    (1.222, 0.561, (1.544, 55.9)),
    (4.203, 0.194, None),
    (4.583, 0.27, (1.64, 23.3)),
    (1.593, 0.171, None),  # 5
    (-9.206, 0.42, (1.544, 55.9)),
    (-0.801, 0.13, None),
    (-0.766, 0.361, (1.64, 23.3)),
    (-0.953, 0.499, None),
    (-1.218, 0.434, (1.544, 55.9)),  # 10
    (29.25, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.247, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.20823, -1.5601e-02, 1.6225e-01, -5.3252e-01, 9.0782e-01, -5.1456e-01, -2.5526e-01, 0.0),
    3: (2.2377, -1.2814e-01, 2.4647e-02, -4.765e-02, -6.9337e-01, 5.0095e-01, -5.8443e-01, 0.0),
    4: (-20.0, -6.1915e-01, 3.275e-01, -1.2497e+00, 1.246e+00, 4.5299e-01, -1.2299e+00, 0.0),
    5: (-0.42417, -4.0119e-01, 3.7949e-01, -4.2583e-01, -1.8399e-01, 1.0461e+00, -3.8631e-01, 0.0),
    6: (-1.0, 1.1033e-02, 4.16e-01, -2.8706e-02, -4.2066e-01, -1.2194e+00, 3.4416e+00, -2.1947e+00),
    7: (-0.63745, 6.9696e-01, -1.6015e-01, 1.5275e-01, 2.9951e-01, -3.7929e-01, 1.395e-01, -1.1259e-01),
    8: (-2.1912, 7.7386e-01, -8.2303e-01, 8.4558e-01, -6.5923e-01, 1.4371e-01, 1.8843e-01, -1.2459e-01),
    9: (-1.1168, 3.7818e-01, -2.1561e-01, 1.7102e-01, 4.4316e-02, -8.1419e-02, -4.3827e-02, 3.3316e-02),
    10: (-4.8785, -1.1043e-01, 1.0374e-01, -1.1571e-01, 5.5927e-02, 2.9237e-02, -2.9896e-02, 6.3162e-03),
    11: (-1.0, -5.0683e-02, 2.5786e-02, -2.9297e-02, 1.33e-02, -1.6619e-03, -5.8056e-04, 1.5925e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817385B2/embodiment-7")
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
