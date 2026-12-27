"""US10545315B2/embodiment-8: miniature camera lens, 5 elements, 9.89 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.89 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.751, None),  # 1: stop
    (2.442, 1.283, (1.545, 56.1)),
    (-90.909, 0.1, None),
    (47.619, 0.35, (1.66, 20.4)),
    (2.733, 0.583, None),  # 5
    (3.202, 1.147, (1.671, 19.3)),
    (-30.802, 0.219, None),
    (-3.798, 0.35, (1.66, 20.4)),
    (-123.457, 0.761, None),
    (-2.881, 1.259, (1.544, 56)),  # 10
    (-4.498, 1.41, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.795, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10451, -1.3419e-03, -1.6155e-04, 2.7971e-04, -2.0738e-04, 6.4984e-05, -6.8927e-06, 0.0),
    3: (-90.0, 2.3581e-02, -1.4959e-02, 5.6791e-03, -9.4292e-04, -6.0987e-05, 2.8801e-05, 0.0),
    4: (40.12, 3.7673e-02, -2.8161e-02, 9.4943e-03, -3.1066e-04, -7.7497e-04, 1.537e-04, 0.0),
    5: (-2.8343, 4.9739e-02, -1.8754e-02, 7.065e-03, 2.4433e-03, -1.969e-03, 3.7353e-04, 0.0),
    6: (-1.2561, -1.658e-03, -1.6343e-05, -4.3484e-03, 4.7253e-03, -1.5493e-03, 1.7894e-04, 0.0),
    7: (-98.538, -4.5069e-02, -7.7786e-03, 2.3271e-02, -1.2662e-02, 2.8955e-03, -2.2973e-04, 0.0),
    8: (-29.489, 4.9568e-02, 6.7221e-03, -5.4686e-02, 6.2766e-02, -3.7478e-02, 1.0866e-02, -1.2105e-03),
    9: (98.576, 1.7142e-01, -8.5227e-05, -7.9438e-02, 9.3026e-02, -5.828e-02, 1.8851e-02, -2.4621e-03),
    10: (0.39427, 2.6882e-02, -4.0059e-02, 9.9393e-02, -1.2532e-01, 8.3916e-02, -2.7852e-02, 3.6804e-03),
    11: (2.6901, 3.3059e-03, -3.1898e-03, 3.966e-03, -3.0742e-03, 1.177e-03, -2.1949e-04, 1.5669e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-8")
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
