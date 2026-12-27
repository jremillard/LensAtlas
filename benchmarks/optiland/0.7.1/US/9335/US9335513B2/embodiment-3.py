"""US9335513B2/embodiment-3: miniature camera lens, 7 elements, 4.62 mm, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.62 / 7

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.959416, 1.969, (1.535, 56.3)),  # 1
    (1.815106, 1.516, None),
    (4.662425, 0.7, (1.65, 21.4)),
    (3.534092, 0.796, None),
    (-21.265512, 1.011, (1.535, 56.3)),  # 5
    (-5.204419, 0.086, None),
    (INF, 0.114, None),  # 7: stop
    (-16.236668, 0.7, (1.544, 55.9)),
    (5.443969, 0.246, None),
    (2.318196, 1.18, (1.544, 55.9)),  # 10
    (-8.752174, 0.15, None),
    (2.878664, 0.6, (1.65, 21.4)),
    (1.288461, 0.953, None),
    (1.019347, 1.479, (1.544, 55.9)),
    (1.253942, 0.55, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.899, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.666904, 8.49057e-03, 1.55642e-03, -3.97804e-04, 1.86872e-05, 0.0),
    2: (-1.806674, 1.09523e-01, -2.88681e-02, 2.14788e-03, -2.92377e-05, 0.0),
    3: (-6.23609, 2.46714e-03, -3.0398e-04, 2.49245e-04, 0.0, 0.0),
    4: (-20.2745, -1.31458e-02, 6.88093e-03, 7.60282e-04, 0.0, 0.0),
    5: (48.9999, -1.00515e-01, 5.71899e-02, 2.76976e-02, -8.92788e-02, 0.0),
    6: (2.52522, -2.66654e-01, 2.76361e-01, -1.17633e+00, 8.57404e-01, 0.0),
    8: (49.0018, -2.59507e-01, -2.85163e+00, 2.16117e+01, -5.6736e+01, 0.0),
    9: (4.1339, -3.23313e-01, -9.53353e-02, 1.20016e-01, -3.26864e-02, 0.0),
    10: (-9.10958, -6.85279e-02, -3.20876e-02, -3.92679e-02, -7.43108e-04, 0.0),
    11: (35.3378, -6.44253e-02, 1.84405e-02, -1.18612e-02, -5.29977e-05, 0.0),
    12: (-51.0, -8.26997e-02, -3.83203e-03, 1.42459e-03, -7.24289e-06, -3.40028e-06),
    13: (-18.8511, -3.97196e-02, 1.81845e-03, 1.391e-04, -3.23522e-05, 3.0216e-07),
    14: (-5.86405, -3.47272e-03, -1.83918e-03, 4.41056e-04, 0.0, 0.0),
    15: (-51.0, -2.83377e-02, 2.74542e-03, 1.44976e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335513B2/embodiment-3")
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
