"""US11194126B2/embodiment-2: wide-angle lens, 5 elements, 1.71 mm, f/1.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.71 / 1.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.675, 0.71, (1.536, 56.1)),  # 1
    (-65.86, 0.762, None),
    (INF, 0.0, None),  # 3: stop
    (4.185, 1.079, (1.641, 19.5)),
    (-1.419, 0.02, None),  # 5
    (4.748, 0.254, (1.641, 19.5)),
    (1.421, 0.494, None),
    (42.287, 1.041, (1.641, 19.5)),
    (-0.782, 0.02, None),
    (1.156, 0.251, (1.641, 19.5)),  # 10
    (0.489, 0.7, None),
    (INF, 0.11, (1.508, 64.2)),
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-21.444, 6.5464e-02, -1.7888e-02, 3.2814e-03, 6.2937e-05, -1.4662e-04, 1.5981e-05, 0.0),
    2: (89.558, 2.6641e-01, -1.0545e-01, 2.7165e-02, 9.6735e-02, -6.8008e-02, 1.4039e-02, 0.0),
    4: (11.103, -1.7039e-02, 9.7114e-03, -1.0667e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-0.24865, 1.1763e-01, -1.1928e-01, 5.4843e-02, -2.7342e-02, 0.0, 0.0, 0.0),
    6: (13.938, -3.8444e-01, 4.7481e-01, -6.0527e-01, 4.2177e-01, -1.0775e-01, 0.0, 0.0),
    7: (-4.8792, -3.6324e-01, 6.9313e-01, -9.8433e-01, 8.5609e-01, -4.0653e-01, 8.5622e-02, 0.0),
    8: (-45.05, 1.0305e-02, 4.1107e-02, -3.4763e-02, 1.5007e-02, -6.3796e-03, 1.2144e-03, 0.0),
    9: (-6.4806, -1.4755e-01, 1.2643e-01, -2.4505e-02, 1.7328e-03, -4.0879e-03, 1.8055e-03, -2.2314e-04),
    10: (-1.717, -4.4551e-01, 3.8466e-01, -2.1159e-01, 7.1142e-02, -1.4481e-02, 1.6699e-03, -8.3591e-05),
    11: (-3.514, -1.7804e-01, 1.2132e-01, -5.6221e-02, 1.3023e-02, -8.7583e-04, -1.8488e-04, 2.7433e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194126B2/embodiment-2")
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
