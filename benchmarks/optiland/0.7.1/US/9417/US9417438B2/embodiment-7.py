"""US9417438B2/embodiment-7: wide-angle lens, 5 elements, 1.67 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.67 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.668, 0.304, (1.544, 55.9)),  # 1
    (4.383, 0.354, None),
    (INF, 0.05, None),  # 3: stop
    (12.74, 0.392, (1.544, 55.9)),
    (-2.356, 0.03, None),  # 5
    (2.518, 0.23, (1.639, 23.5)),
    (1.713, 0.124, None),
    (-4.041, 0.732, (1.544, 55.9)),
    (-0.566, 0.03, None),
    (0.914, 0.27, (1.639, 23.5)),  # 10
    (0.445, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.394, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-15.073, 4.763e-01, -4.3915e-01, 6.8975e-01, -2.6464e-01, 1.7794e-02, 0.0, 0.0),
    2: (11.637, 9.5819e-01, -2.6275e+00, 9.9575e+00, -1.5109e+01, 6.513e+00, 0.0, 0.0),
    4: (30.998, -1.0157e-01, -3.148e+00, 3.6055e+01, -2.3885e+02, 4.4466e+02, 0.0, 0.0),
    5: (10.33, -1.0781e+00, 1.5465e+00, 3.5003e+00, -2.8964e+01, 2.6452e+01, 0.0, 0.0),
    6: (-3.5762, -1.0518e+00, -1.6845e+00, 2.4828e+01, -1.0018e+02, 1.9271e+02, -1.3934e+02, 0.0),
    7: (-3.5817, 2.2954e-01, -4.3746e+00, 1.9882e+01, -4.7261e+01, 5.7542e+01, -2.7582e+01, 0.0),
    8: (0.32665, 8.5629e-01, -3.0347e+00, 7.4471e+00, -5.8438e+00, -1.1151e+01, 2.5712e+01, -1.4728e+01),
    9: (-1.7372, 6.2278e-01, -4.2714e+00, 1.5599e+01, -3.6966e+01, 5.4407e+01, -4.1409e+01, 1.2219e+01),
    10: (-4.114, -7.2931e-01, 7.8097e-01, -1.8398e+00, 3.5116e+00, -3.6643e+00, 1.9355e+00, -4.038e-01),
    11: (-3.6431, -4.6825e-01, 2.8856e-01, -2.576e-02, -1.412e-01, 1.2941e-01, -5.1642e-02, 8.0737e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417438B2/embodiment-7")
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
