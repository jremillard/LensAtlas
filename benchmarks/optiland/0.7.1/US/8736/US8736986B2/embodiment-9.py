"""US8736986B2/embodiment-9: miniature camera lens, 2 elements, 2.52 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.52 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.052, None),  # 1: stop
    (1.519, 1.13, (1.542, 62.9)),
    (-3.813, 0.208, None),
    (INF, 0.25, None),
    (5.621, 0.785, (1.583, 30.2)),  # 5
    (1.324, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.1073, -2.4062e-01, 3.4263e+00, -2.0961e+01, 5.3883e+01, -4.4781e+01, 0.0),
    3: (29.693, -3.3346e-01, 7.715e-01, -2.5063e+00, 3.5133e+00, -1.1763e+00, 0.0),
    5: (-21.781, -7.5129e-01, -7.5961e-01, 8.3546e+00, -4.3666e+01, 9.751e+01, -8.9778e+01),
    6: (-6.9281, -2.068e-01, 1.9378e-01, -2.026e-01, 1.3602e-01, -5.2423e-02, 8.5947e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736986B2/embodiment-9")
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
