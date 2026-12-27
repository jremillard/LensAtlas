"""US9091801B2/embodiment-8: miniature camera lens, 5 elements, 3.82 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.82 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.255, None),  # 1: stop
    (1.506, 0.559, (1.535, 55.7)),
    (3.434, 0.05, None),
    (3.142, 0.244, (1.543, 56.5)),
    (3.841, 0.443, None),  # 5
    (-4.936, 0.355, (1.634, 23.8)),
    (-5.883, 0.49, None),
    (28.331, 0.415, (1.583, 30.2)),
    (7.954, 0.09, None),
    (1.833, 0.978, (1.53, 55.8)),  # 10
    (1.495, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.33, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.12346, -1.8157e-02, 8.2283e-02, -2.3762e-01, 3.1299e-01, -2.0931e-01, 4.3794e-02, 0.0),
    3: (-30.0, -1.0745e-01, -1.3304e-01, 7.7007e-01, -1.3526e+00, 1.2662e+00, -4.7683e-01, 0.0),
    4: (-4.9786, -2.447e-01, 4.6385e-02, 6.8759e-01, -1.1821e+00, 9.9409e-01, -2.9315e-01, 7.8381e-04),
    5: (-3.7701, -8.2023e-02, -4.1113e-02, 2.6691e-01, -1.5525e-01, -3.8329e-01, 3.6402e-01, 0.0),
    6: (5.0, -1.6085e-01, -1.9083e-01, -2.348e-01, 2.0969e+00, -5.0537e+00, 5.2338e+00, -1.9447e+00),
    7: (-14.439, -1.0917e-01, -5.2213e-02, -5.7076e-01, 1.9328e+00, -2.6397e+00, 1.7543e+00, -4.3463e-01),
    8: (5.0, 3.1183e-01, -5.9009e-01, 5.7072e-01, -3.9378e-01, 1.5783e-01, -3.0195e-02, 1.9712e-03),
    9: (-9.0908, 1.2505e-01, -1.6324e-01, 8.9614e-02, -3.8718e-02, 1.224e-02, -2.146e-03, 1.4975e-04),
    10: (-1.6809, -3.3515e-01, 2.0175e-01, -7.208e-02, 1.6717e-02, -2.43e-03, 1.9975e-04, -7.0999e-06),
    11: (-3.5257, -1.5152e-01, 8.5755e-02, -3.84e-02, 1.132e-02, -1.9632e-03, 1.7934e-04, -6.6349e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091801B2/embodiment-8")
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
