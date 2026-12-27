"""US10502933B2/embodiment-6: miniature camera lens, 7 elements, 3.546 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.546 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.88430929, 0.984, (2.001, 29.13)),  # 1
    (8.674788468, 9.959, None),
    (-38.48891623, 0.877, (1.702, 41.15)),
    (9.914991596, 2.551, None),
    (59.83784628, 16.146, (2.002, 19.32)),  # 5
    (-26.81847543, 5.302, None),
    (INF, 0.2, None),  # 7: stop
    (26.15933327, 2.538, (1.497, 81.56)),
    (-12.8276443, 0.213, None),
    (10.42549518, 3.825, (1.497, 81.56)),  # 10
    (-17.20317991, 0.249, None),
    (160.2867233, 0.852, (2.002, 19.32)),
    (8.711865252, 2.333, None),
    (9.346454099, 7.952, (1.487, 70.44)),
    (53.36494381, 0.777, None),  # 15
    (INF, 1.0, (1.517, 64.2)),
    (INF, 1.009, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.4162347, 3.567992e-06, 0.0, 0.0, 0.0),
    2: (-0.1621617, -1.060193e-05, 0.0, 0.0, 0.0),
    3: (0.0, -2.509887e-05, -6.119929e-07, 3.698215e-08, -3.062447e-10),
    4: (0.0, 1.399794e-04, 2.322027e-07, -1.343334e-07, 3.505012e-09),
    5: (0.0, 4.797559e-05, -1.803934e-06, 0.0, 0.0),
    6: (0.0, 6.503323e-05, -6.074623e-07, 0.0, 0.0),
    8: (0.0, 1.833803e-04, -5.433956e-06, 0.0, 0.0),
    9: (0.0, 1.535885e-04, -1.023699e-06, 0.0, 0.0),
    10: (0.0, -2.831492e-04, -2.020471e-06, 0.0, 0.0),
    11: (0.0, -1.526129e-04, -6.606161e-07, 0.0, 0.0),
    12: (0.0, -2.322772e-04, 2.4889e-06, 0.0, 0.0),
    13: (0.0, -2.562242e-04, -1.478217e-06, 0.0, 0.0),
    14: (0.0, 1.575578e-05, -8.660583e-06, 2.049024e-07, -4.410967e-09),
    15: (0.0, 3.368237e-04, 5.143847e-06, 4.329106e-08, -8.440398e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502933B2/embodiment-6")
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
