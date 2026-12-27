"""US8743483B2/embodiment-1: miniature camera lens, 6 elements, 3.59 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.59 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.746, 0.25, (1.64, 23.3)),  # 1
    (1.244, 0.288, None),
    (INF, -0.218, None),  # 3: stop
    (1.589, 0.549, (1.544, 55.9)),
    (-8.745, 0.794, None),  # 5
    (-2.326, 0.26, (1.64, 23.3)),
    (-5.117, 0.09, None),
    (1.59, 0.25, (1.544, 55.9)),
    (1.826, 0.214, None),
    (-47.176, 0.332, (1.544, 55.9)),  # 10
    (-1.89, 0.151, None),
    (1.958, 0.448, (1.535, 56.3)),
    (0.888, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.48, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.1131, -5.9422e-02, -2.2999e-02, 4.2931e-02, -9.104e-02, 7.9903e-02, -2.5209e-02, 0.0),
    2: (-0.79205, -1.6597e-01, -2.3166e-03, 9.5336e-02, -2.3585e-01, 2.7291e-01, -1.1856e-01, 0.0),
    4: (-1.5506, -1.9132e-02, -1.3944e-03, 3.2381e-03, 2.8567e-02, -1.9231e-02, 0.0, 0.0),
    5: (1.8589, -4.3281e-02, 2.9578e-02, -7.976e-02, 1.1884e-01, -5.6474e-02, 0.0, 0.0),
    6: (3.1166, -1.3482e-02, -1.727e-02, -1.687e-01, 6.3652e-01, -5.3656e-01, 1.5072e-01, 0.0),
    7: (-11.417, -1.0575e-01, -1.6497e-01, 2.5136e-01, -6.954e-02, 1.2719e-02, -7.9551e-03, 0.0),
    8: (-1.8258, -4.9072e-02, -1.6766e-01, 1.2466e-01, -1.6547e-02, -1.7143e-02, 5.251e-03, 0.0),
    9: (-7.5003, 1.7744e-01, -3.5637e-01, 1.8421e-01, 4.072e-03, -4.0545e-02, 1.4387e-02, -1.5688e-03),
    10: (-19.909, 3.6564e-01, -3.4277e-01, 1.3101e-01, -1.4462e-02, -7.4273e-03, 2.8249e-03, -2.8573e-04),
    11: (-4.5508, 4.2766e-01, -2.7471e-01, 7.9331e-02, -8.1307e-03, -1.0793e-03, 3.0689e-04, -1.7869e-05),
    12: (-8.2995, -1.8338e-01, 5.5724e-02, 1.881e-02, -1.4738e-02, 3.4387e-03, -3.522e-04, 1.3172e-05),
    13: (-4.2575, -1.604e-01, 9.5058e-02, -4.0427e-02, 1.1003e-02, -1.8354e-03, 1.7417e-04, -7.254e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743483B2/embodiment-1")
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
