"""US10209488B2/embodiment-8: wide-angle lens, 5 elements, 2.17 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.17 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.331, 0.3, (1.545, 56.1)),  # 1
    (-37.021, 0.7, None),
    (INF, -0.008, None),  # 3: stop
    (3.798, 0.898, (1.545, 56.1)),
    (-1.146, 0.036, None),  # 5
    (2.973, 0.25, (1.66, 20.4)),
    (1.457, 0.513, None),
    (-2.382, 0.773, (1.545, 56.1)),
    (-0.988, 0.258, None),
    (1.748, 0.432, (1.639, 23.3)),  # 10
    (0.764, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.6653, 3.6243e-01, -2.842e-01, 1.8677e-01, -7.0018e-02, 1.0495e-02, -3.3501e-04, 0.0),
    2: (90.0, 4.6556e-01, -2.2144e-01, 1.9512e-01, -2.9218e-01, 7.473e-01, -4.8545e-01, 0.0),
    4: (-75.19, 1.799e-01, -7.3281e-01, 2.7465e+00, -8.4167e+00, 9.8899e+00, 0.0, 0.0),
    5: (-0.94879, 1.728e-01, -1.0341e+00, 2.7356e+00, -3.9844e+00, 2.0459e+00, 0.0, 0.0),
    6: (3.0239, -1.4209e-01, -4.1427e-01, 1.1896e+00, -1.6041e+00, 7.9936e-01, -9.1431e-02, 0.0),
    7: (-1.4405, -2.4127e-01, 1.8456e-01, -2.2518e-02, -1.4606e-01, 1.2879e-01, -3.4776e-02, 0.0),
    8: (1.5227, 1.0788e-01, -1.7473e-01, 7.9038e-02, 2.8166e-01, -3.6692e-01, 1.7613e-01, -3.2113e-02),
    9: (-1.0947, 5.8613e-02, -1.06e-01, 1.4279e-01, -2.287e-01, 2.365e-01, -1.0506e-01, 1.6393e-02),
    10: (-18.415, -2.2484e-01, 4.311e-02, 1.7743e-02, -1.3734e-02, 4.4474e-03, -7.2256e-04, 4.6312e-05),
    11: (-4.5394, -1.532e-01, 8.0592e-02, -2.9375e-02, 6.5168e-03, -8.2558e-04, 4.9261e-05, -6.8728e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209488B2/embodiment-8")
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
