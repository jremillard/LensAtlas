"""US8879169B2/embodiment-7: miniature camera lens, 3 elements, 1.85 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.85 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.023, None),  # 1: stop
    (0.754, 0.6, (1.53, 55.8)),
    (28.571, 0.15, None),
    (-0.669, 0.18, (1.633, 23.4)),
    (-1.076, 0.03, None),  # 5
    (1.308, 0.6, (1.544, 55.9)),
    (1.029, 0.2, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.05, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.059, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.609, 3.3977e+00, -2.4662e+01, 1.5043e+02, -4.4466e+02, -7.8028e+01, 0.0),
    3: (0.0, 2.9918e-01, -1.3755e+01, 5.3979e+01, -3.1441e+02, 5.5494e+02, 0.0),
    4: (0.18291, 4.0789e+00, -3.9511e+01, 1.9206e+02, -7.0922e+02, 8.8324e+02, 0.0),
    5: (-9.5849, -2.3312e-01, 2.0008e+00, -1.8627e+01, 1.7973e+02, -3.5535e+02, 0.0),
    6: (-40.148, -1.6238e+00, 3.2805e+00, -1.6186e+00, -1.0272e-01, -4.524e-01, -1.989e+00),
    7: (-10.257, -4.4915e-01, 5.7265e-01, -4.699e-01, 2.6699e-03, 2.4833e-01, -1.3839e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879169B2/embodiment-7")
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
