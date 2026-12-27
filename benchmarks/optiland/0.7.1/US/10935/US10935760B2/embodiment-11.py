"""US10935760B2/embodiment-11: miniature camera lens, 7 elements, 5.8 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.8 / 1.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.728, None),  # 1: stop
    (1.889, 0.945, (1.545, 56.1)),
    (162.353, 0.126, None),
    (-12.721, 0.3, (1.65, 21.5)),
    (84.597, 0.16, None),  # 5
    (-24.956, 0.26, (1.634, 23.8)),
    (6.47, 0.146, None),
    (INF, 0.104, None),
    (9.485, 0.367, (1.614, 26)),
    (9.555, 0.186, None),  # 10
    (9.678, 0.277, (1.614, 26)),
    (37.085, 0.657, None),
    (126.966, 1.28, (1.566, 37.4)),
    (71.87, 0.619, None),
    (35.697, 0.305, (1.534, 55.9)),  # 15
    (3.213, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.203, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.32631, 5.7853e-03, -2.2777e-04, 7.4122e-03, -8.694e-03, 4.6917e-03, -9.8916e-04, 0.0, 0.0, 0.0),
    3: (81.291, -1.5725e-03, 9.2872e-03, -5.6263e-03, 1.3218e-03, -1.6604e-04, 0.0, 0.0, 0.0, 0.0),
    4: (63.443, 2.8327e-03, 3.9149e-02, -3.6829e-02, 2.561e-02, -1.0192e-02, 2.0236e-03, 0.0, 0.0, 0.0),
    5: (64.475, -1.0876e-02, 3.3327e-02, -1.7502e-02, 4.7812e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (90.0, -1.9154e-02, 2.0865e-02, -1.5251e-02, 4.0325e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-69.939, 3.776e-02, -6.4812e-03, -6.7069e-03, 2.266e-02, -2.2834e-02, 8.6777e-03, 0.0, 0.0, 0.0),
    9: (49.175, -8.2156e-02, 4.7407e-02, -1.0124e-01, 8.8388e-02, -5.1805e-02, 1.1353e-02, 0.0, 0.0, 0.0),
    10: (31.348, -1.2091e-01, 6.2355e-02, -8.3052e-02, 5.6095e-02, -2.5648e-02, 5.8e-03, 0.0, 0.0, 0.0),
    11: (-90.0, -9.4177e-02, 2.676e-02, 2.0413e-02, -3.0516e-02, 1.4324e-02, -2.516e-03, 0.0, 0.0, 0.0),
    12: (-0.000000000000036425, -5.7983e-02, 1.0237e-02, 3.4518e-02, -2.5947e-02, 7.96e-03, -1.1705e-03, 6.745e-05, 0.0, 0.0),
    13: (48.609, -4.3669e-02, 6.9923e-03, -8.1727e-03, 7.9093e-03, -3.8542e-03, 1.0577e-03, -1.6406e-04, 1.3322e-05, -4.387e-07),
    14: (-20.65, -1.9943e-02, -4.8507e-03, 4.6158e-03, -2.2299e-03, 6.8427e-04, -1.2935e-04, 1.4432e-05, -8.8042e-07, 2.2972e-08),
    15: (90.0, -1.3329e-01, 6.3054e-02, -2.0704e-02, 4.8797e-03, -7.6995e-04, 7.7623e-05, -4.7733e-06, 1.6303e-07, -2.3731e-09),
    16: (-21.074, -7.6201e-02, 2.8517e-02, -6.8439e-03, 1.0811e-03, -1.149e-04, 8.5075e-06, -4.4998e-07, 1.578e-08, -2.6633e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-11")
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
