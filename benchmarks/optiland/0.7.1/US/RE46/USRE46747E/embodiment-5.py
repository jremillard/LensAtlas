"""USRE46747E/embodiment-5: miniature camera lens, 5 elements, 2.77 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.77 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.02752, 0.422, (1.544, 55.9)),  # 1
    (11.9204, 0.007, None),
    (INF, 0.067, None),  # 3: stop
    (-27.933, 0.23, (1.64, 23.3)),
    (2.7131, 0.146, None),  # 5
    (3.0151, 0.264, (1.544, 55.9)),
    (9.771, 0.326, None),
    (-1.3679, 0.303, (1.64, 23.3)),
    (-1.73363, 0.062, None),
    (1.35922, 0.623, (1.544, 55.9)),  # 10
    (0.92894, 0.4, None),
    (INF, 0.1, (1.516, 64.1)),
    (INF, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.343318, -3.36501e-02, 2.50508e-02, -8.11433e-01, 7.34044e-01, -2.11137e+00, 6.5942e-01, 0.0),
    2: (-384.768, -3.92263e-01, 7.1473e-01, -1.10836e+00, 1.56618e-01, -4.24482e-01, -1.61826e-01, 0.0),
    4: (0.0, -3.52197e-01, 2.11016e+00, -2.30435e+00, 6.30659e-01, -4.21843e-01, 2.70839e-01, 0.0),
    5: (-5.47436, -1.60611e-01, 1.97313e+00, -1.90023e+00, 1.77306e+00, -1.72994e-01, 1.9208e-01, 0.0),
    6: (-26.9833, -3.70184e-01, 5.45888e-03, 1.28146e+00, -1.48368e+00, -3.03682e+00, 5.86777e+00, -3.70015e+00),
    7: (-30.0, -1.70307e-01, -4.48634e-01, 1.00739e+00, -1.30601e-01, -8.70973e-02, -6.63675e-01, 0.0),
    8: (-18.2327, 1.2611e-01, -1.41052e+00, 1.88321e+00, -1.09476e+00, 2.38898e-01, -2.35952e-02, 1.00283e-01),
    9: (0.271553, 2.38866e-01, -4.98677e-01, 1.32517e-01, 3.93077e-01, -9.29186e-02, -3.18795e-01, 1.66194e-01),
    10: (-23.3863, -3.52152e-01, 1.87769e-01, -5.29516e-02, 9.35449e-03, 4.99858e-03, -3.13159e-03, 4.3156e-04),
    11: (-8.4477, -1.46856e-01, 7.7538e-02, -3.6297e-02, 1.01599e-02, -2.20638e-03, 2.80074e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46747E/embodiment-5")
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
