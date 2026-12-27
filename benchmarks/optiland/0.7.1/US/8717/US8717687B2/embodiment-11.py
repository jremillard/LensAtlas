"""US8717687B2/embodiment-11: miniature camera lens, 5 elements, 2.88 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.70206, 0.544, (1.544, 55.9)),  # 1
    (-9.3, 0.07, None),
    (INF, 0.07, None),  # 3: stop
    (-4.3943, 0.25, (1.64, 23.3)),
    (-21.5641, 0.181, None),  # 5
    (13.2529, 0.266, (1.64, 23.3)),
    (4.1071, 0.166, None),
    (-2.39845, 0.741, (1.544, 55.9)),
    (-0.6944, 0.271, None),
    (15.3274, 0.32, (1.544, 55.9)),  # 10
    (0.91186, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-17.4813, 3.70775e-01, -6.62183e-01, 8.13878e-01, -5.38015e-01, -1.09322e-01, 1.95792e-01, 0.0),
    2: (39.628, 5.80779e-02, -1.16752e-01, -3.83223e-01, 1.60306e+00, -2.45244e+00, 1.41639e+00, 0.0),
    4: (-79.8755, 8.85667e-02, -1.96651e-01, 6.82721e-01, -2.11159e+00, 5.18913e+00, -4.51671e+00, 0.0),
    5: (60.1826, 2.49009e-03, -5.62739e-01, 1.47589e+00, -1.76405e+00, 2.95508e+00, -1.14527e+00, 0.0),
    6: (-22.4526, -6.6341e-01, 6.16472e-01, -5.68899e+00, 1.46955e+01, -9.86865e+00, 0.0, 0.0),
    7: (2.04883, -3.53352e-01, 7.28882e-01, -3.13024e+00, 7.6791e+00, -1.00295e+01, 6.92624e+00, -2.06552e+00),
    8: (-17.3575, -1.84682e-01, 8.81343e-01, -1.44652e+00, 1.1972e+00, -3.86677e-01, -4.07867e-02, 0.0),
    9: (-3.01466, -3.76926e-01, 4.47578e-01, -4.8085e-01, 4.87654e-01, -1.65989e-01, 0.0, 0.0),
    10: (-0.929334, -2.52764e-01, 1.56983e-01, -2.74686e-02, -3.85036e-02, 2.50084e-02, -4.23134e-03, 0.0),
    11: (-6.33128, -2.04917e-01, 1.51855e-01, -8.52143e-02, 2.87584e-02, -5.55777e-03, 4.69176e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-11")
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
