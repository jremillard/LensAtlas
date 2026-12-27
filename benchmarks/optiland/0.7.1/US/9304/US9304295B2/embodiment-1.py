"""US9304295B2/embodiment-1: miniature camera lens, 6 elements, 3.48 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.48 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.615, 0.265, (1.535, 56.3)),  # 1
    (3.299, 0.059, None),
    (INF, 0.013, None),  # 3: stop
    (1.69, 0.604, (1.535, 56.3)),
    (-22.222, 0.304, None),  # 5
    (-7.893, 0.45, (1.544, 55.9)),
    (-2.116, 0.111, None),
    (-1.143, 0.6, (1.614, 25.6)),
    (-2.408, 0.164, None),
    (4.577, 0.393, (1.607, 26.6)),  # 10
    (3.901, 0.05, None),
    (1.513, 0.856, (1.535, 55.7)),
    (1.324, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.426, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-22.944, -6.8954e-02, 1.9297e-01, -3.3662e-01, 3.5256e-01, -1.4099e-01, 0.0, 0.0),
    2: (-5.8988, -4.9272e-01, 1.2409e+00, -2.1483e+00, 2.259e+00, -1.0137e+00, 0.0, 0.0),
    4: (0.37232, -4.8782e-01, 9.0134e-01, -1.6676e+00, 1.7666e+00, -1.0489e+00, 1.3773e-01, 0.0),
    5: (-10.0, -1.467e-01, -1.8517e-01, 3.5582e-01, -6.4283e-01, 6.3077e-01, -2.6431e-01, 0.0),
    6: (0.99575, -1.423e-01, -1.0721e-01, 2.9455e-02, 9.3318e-02, -8.5079e-02, 5.1979e-02, 0.0),
    7: (0.21115, -1.9414e-01, -3.7355e-02, 2.0034e-01, -1.4831e-01, -2.472e-02, 5.8899e-02, 0.0),
    8: (-0.98415, -1.2741e-01, 7.1761e-02, 4.1541e-01, -8.0823e-01, 6.1834e-01, -1.6396e-01, 0.0),
    9: (-1.2953, -1.9677e-01, 3.0672e-01, -2.3159e-01, 1.1391e-01, -3.2704e-02, 6.4351e-03, 0.0),
    10: (-6.4675, -1.0299e-02, -1.3503e-01, 1.0471e-01, -4.7598e-02, -6.6142e-04, 4.2702e-03, 0.0),
    11: (-8.3801, 1.1333e-01, -3.1087e-01, 2.9507e-01, -1.7352e-01, 6.1105e-02, -1.1337e-02, 8.4312e-04),
    12: (-4.528, -1.6057e-01, 1.8198e-02, 2.067e-02, -9.7313e-03, 2.1497e-03, -2.6478e-04, 1.1074e-05),
    13: (-1.7474, -1.9699e-01, 1.0587e-01, -4.4086e-02, 1.2957e-02, -2.4237e-03, 2.5292e-04, -1.121e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9304295B2/embodiment-1")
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
