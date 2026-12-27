"""US11125976B2/embodiment-5: wide-angle lens, 4 elements, 1.19 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.19 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.52, 0.186, (1.545, 56.1)),  # 1
    (-1.754, 0.145, None),
    (INF, 0.079, None),  # 3: stop
    (-4.398, 0.2, (1.66, 20.4)),
    (-3.099, 0.03, None),  # 5
    (-3.852, 0.822, (1.544, 56)),
    (-0.549, 0.03, None),
    (0.764, 0.28, (1.66, 20.4)),
    (0.455, 0.33, None),
    (INF, 0.1, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-25.169, 3.5799e-01, -6.8343e-01, 5.5696e-01, -1.3731e-01, -1.1578e-02, 0.0, 0.0),
    2: (-72.539, 3.6014e-01, -1.2548e+00, 1.7284e+00, -7.7396e-01, 0.0, 0.0, 0.0),
    4: (52.898, 1.8884e-01, -1.538e+01, 1.2862e+02, -7.6095e+02, 0.0, 0.0, 0.0),
    5: (-95.951, 1.956e+00, -1.9289e+01, 7.3309e+01, -1.4084e+02, 0.0, 0.0, 0.0),
    6: (-99.0, 2.9465e+00, -2.3758e+01, 1.1072e+02, -2.9306e+02, 4.0786e+02, -2.2833e+02, 0.0),
    7: (-1.757, -4.1326e-01, -1.2501e+00, 1.1502e+01, -4.2757e+01, 6.7539e+01, -3.3172e+01, 0.0),
    8: (-4.6011, -7.5104e-01, 3.4605e+00, -1.5438e+01, 3.8323e+01, -5.4924e+01, 4.1801e+01, -1.2944e+01),
    9: (-3.3273, -2.4398e-01, -1.6036e-01, 4.5116e-01, -4.7238e-01, 2.1901e-01, -3.3361e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125976B2/embodiment-5")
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
