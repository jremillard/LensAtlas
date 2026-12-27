"""US8422146B1/embodiment-4: miniature camera lens, 4 elements, 2.81 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.81 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.41887, 0.399, (1.544, 55.9)),  # 1
    (26.512, 0.035, None),
    (INF, 0.301, None),  # 3: stop
    (-5.3501, 0.23, (1.607, 26.6)),
    (9.5238, 0.2, None),  # 5
    (-2.53098, 0.896, (1.534, 55.1)),
    (-0.61367, 0.099, None),
    (-40.8163, 0.415, (1.534, 55.1)),
    (0.77953, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.433, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-11.5591, 4.8508e-01, -9.93869e-01, 1.82099e+00, -2.91118e+00, 2.03504e+00, -1.32674e+00),
    2: (0.00000000000234394, -4.06348e-02, -2.85251e-01, 6.89055e-02, 2.35979e+00, -2.01508e+01, 3.80088e+01),
    4: (0.0000000000000067424, -1.34833e-01, 3.55726e-01, -8.75937e+00, 4.10638e+01, -1.00158e+02, 9.98312e+01),
    5: (-30.0, 1.96603e-01, -6.2139e-01, 2.11604e+00, -7.54443e+00, 1.36027e+01, -9.19609e+00),
    6: (7.67658, 1.42341e-01, 5.42665e-01, -1.62682e+00, 5.05435e+00, -7.72734e+00, 4.53823e+00),
    7: (-3.80986, -4.96734e-01, 1.00693e+00, -1.46397e+00, 1.30892e+00, -2.99454e-01, -9.2404e-02),
    8: (-30.0, -1.13259e-01, 2.15181e-02, 4.19367e-02, -2.50837e-02, 5.65376e-03, -5.5116e-04),
    9: (-7.4724, -1.54606e-01, 8.81597e-02, -4.07696e-02, 1.01077e-02, -1.04382e-03, -1.23202e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8422146B1/embodiment-4")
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
