"""US9482844B2/embodiment-1: miniature camera lens, 5 elements, 3.67 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.67 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.286, None),  # 1: stop
    (1.452, 0.542, (1.514, 56.8)),
    (-19.008, 0.03, None),
    (13.116, 0.24, (1.583, 30.2)),
    (2.372, 0.338, None),  # 5
    (-68.382, 0.418, (1.65, 21.4)),
    (7.847, 0.236, None),
    (-10.577, 0.698, (1.544, 55.9)),
    (-1.246, 0.706, None),
    (-4.059, 0.3, (1.514, 56.8)),  # 10
    (1.952, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.283, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.8281, 1.93e-01, -4.4905e-02, -3.121e-02, -1.7873e-02, 2.7829e-01, -2.6761e-01, 0.0),
    3: (-89.844, -4.5248e-01, 2.7748e+00, -8.3131e+00, 1.4551e+01, -1.3904e+01, 5.3885e+00, 0.0),
    4: (-99.0, -6.5654e-01, 3.4924e+00, -1.0186e+01, 1.7924e+01, -1.7428e+01, 7.0073e+00, 0.0),
    5: (-18.029, -2.0534e-01, 1.0927e+00, -3.3284e+00, 6.489e+00, -7.0534e+00, 3.2678e+00, 0.0),
    6: (-99.0, -3.6157e-01, 2.5535e-01, -5.8837e-01, 9.8206e-01, -8.9396e-01, 4.2355e-01, 0.0),
    7: (-36.174, -2.1912e-01, 1.1225e-01, 1.693e-02, -7.9707e-02, 7.5468e-02, -1.5363e-02, 0.0),
    8: (6.4077, -2.124e-02, -1.6442e-02, 1.3627e-01, -1.2489e-01, 4.8255e-02, -7.5266e-03, 0.0),
    9: (-6.1407, -2.5466e-01, 3.9598e-01, -4.6022e-01, 4.0948e-01, -2.048e-01, 5.0981e-02, -5.0095e-03),
    10: (-15.001, -1.6887e-01, 1.5074e-01, -1.2447e-01, 6.5017e-02, -1.8076e-02, 2.5185e-03, -1.399e-04),
    11: (-13.201, -7.2986e-02, 3.4946e-02, -1.8224e-02, 5.7535e-03, -1.0409e-03, 1.0492e-04, -4.6128e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482844B2/embodiment-1")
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
