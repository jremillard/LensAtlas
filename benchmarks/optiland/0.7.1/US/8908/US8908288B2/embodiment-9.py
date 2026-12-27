"""US8908288B2/embodiment-9: miniature camera lens, 5 elements, 2.14 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.14 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.006, None),  # 1: stop
    (2.594, 0.356, (1.544, 55.9)),
    (62.194, 0.11, None),
    (2.025, 0.324, (1.544, 55.9)),
    (12.891, 0.105, None),  # 5
    (231.03, 0.27, (1.632, 23.4)),
    (2.513, 0.218, None),
    (-3.398, 0.683, (1.544, 55.9)),
    (-0.561, 0.05, None),
    (4.453, 0.501, (1.583, 30.2)),  # 10
    (0.571, 0.375, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-20.095, -7.5972e-02, -6.0096e-01, 2.0453e+00, -1.4697e+01, 5.6231e-01, 5.4807e-03),
    3: (-50.0, -8.5969e-01, -5.9495e-01, 2.8291e+00, -9.9027e+00, -5.9214e-02, 1.3692e-01),
    4: (-21.403, -4.5346e-01, -1.1971e+00, -4.4368e-01, 3.055e-01, 2.2322e+00, -5.4079e+00),
    5: (-50.0, -5.1447e-01, 1.8239e-02, -1.6531e+00, 4.8368e+00, -2.0724e+00, 0.0),
    6: (-50.0, -9.0657e-01, 1.3287e+00, -9.928e-01, 2.6188e+00, -2.2998e+00, 8.0262e-02),
    7: (-1.0, -5.0101e-01, 7.8753e-01, -6.4419e-01, 2.274e-01, 1.2788e-01, 0.0),
    8: (-1.0, 1.1237e-01, -2.6602e-01, 1.7074e-01, 2.8315e-01, -1.3795e-01, -1.0057e-02),
    9: (-3.2847, -3.2414e-01, 3.2139e-01, -1.5709e-01, -5.5291e-02, 2.5178e-01, -6.1133e-02),
    10: (-1.0, -1.2209e-01, -2.9346e-01, 5.0458e-01, -2.2138e-01, -1.3845e-01, 9.804e-02),
    11: (-5.2198, -1.2311e-01, 2.2392e-03, 5.2424e-02, -2.7372e-02, -3.8515e-03, 3.5376e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908288B2/embodiment-9")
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
