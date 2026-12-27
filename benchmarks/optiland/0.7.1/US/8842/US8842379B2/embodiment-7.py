"""US8842379B2/embodiment-7: wide-angle lens, 4 elements, 1.65 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.65 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.431, 0.458, (1.64, 23.3)),  # 1
    (1.167, 0.216, None),
    (INF, 0.029, None),  # 3: stop
    (-74.237, 0.758, (1.544, 55.9)),
    (-0.625, 0.202, None),  # 5
    (-0.251, 0.23, (1.64, 23.3)),
    (-0.615, 0.052, None),
    (0.608, 0.614, (1.544, 55.9)),
    (54.713, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.533, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.844, 5.684e-01, -5.5062e-01, 7.6816e-01, -2.9983e-01, -6.3313e-02),
    2: (2.9343, 1.606e-01, -5.3901e-01, -2.2273e+00, -1.6346e+00, -2.1712e+01),
    4: (-50.0, -5.2604e-01, 2.5457e+00, -3.5186e+01, -5.6533e+00, 7.1115e+02),
    5: (-0.80894, -2.2791e-01, -3.907e-01, -2.7095e+00, 5.7128e+00, 6.0354e-06),
    6: (-2.0226, -1.4188e+00, 1.9489e+00, -7.0908e-01, 1.2382e+01, -1.7647e+01),
    7: (-0.76131, 3.8724e-01, -8.3592e-01, 1.9635e+00, -1.0249e+00, -3.0406e-02),
    8: (-7.356, 4.5043e-03, 2.1228e-02, -5.8452e-02, 1.8788e-02, -2.1417e-03),
    9: (75.0, 6.121e-02, 1.4928e-02, -6.8749e-02, 2.7937e-02, -3.767e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842379B2/embodiment-7")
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
