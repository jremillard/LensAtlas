"""US10768394B2/embodiment-10: miniature camera lens, 4 elements, 1.83 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.83 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.082, None),  # 1: stop
    (-0.796, 0.239, (1.536, 56.1)),
    (-0.902, 0.036, None),
    (-21.848, 0.553, (1.535, 56)),
    (-70.337, 0.44, None),  # 5
    (1.99, 1.161, (1.535, 56)),
    (-0.824, 0.429, None),
    (-0.466, 0.706, (1.641, 19.5)),
    (-0.75, 0.937, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.0596, 7.5305e-01, -1.521e+00, 3.0399e+00, -8.6984e-01, 0.0, 0.0, 0.0),
    3: (0.43075, 1.0058e+00, 1.927e-01, -5.7916e+00, 2.2768e+01, 1.3024e+01, 4.9403e+00, 0.0),
    4: (99.0, -6.3512e-01, 6.4212e-01, -4.1628e+00, 4.8426e+00, 0.0, 0.0, 0.0),
    5: (99.0, -9.7949e-01, 1.4516e+00, -4.0285e+00, 7.9359e+00, -9.5981e+00, 0.0, 0.0),
    6: (-2.8915, -3.1786e-01, 2.6786e-02, -6.7924e-02, -4.7259e-01, 7.8124e-01, -2.8424e-01, 0.0),
    7: (-0.90835, 3.2093e-01, -5.4348e-01, 4.5296e-01, -2.178e-01, 2.6593e-02, 1.5174e-02, 0.0),
    8: (-2.1659, -3.2352e-02, -1.7156e-01, 3.5531e-01, -2.3322e-01, 7.0004e-02, -8.2173e-03, 0.0),
    9: (-2.1405, 2.3604e-02, -8.0987e-02, 6.3378e-02, -1.351e-02, -7.2503e-03, 4.4047e-03, -6.5667e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
