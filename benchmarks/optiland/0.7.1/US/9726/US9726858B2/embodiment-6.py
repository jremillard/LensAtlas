"""US9726858B2/embodiment-6: miniature camera lens, 6 elements, 6.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.511, None),  # 1: stop
    (1.443, 0.755, (1.544, 55.9)),
    (-12.99, 0.035, None),
    (8.114, 0.246, (1.639, 23.5)),
    (1.995, 0.225, None),  # 5
    (65.131, 0.24, (1.53, 55.8)),
    (6.015, 0.231, None),
    (9.462, 1.193, (1.53, 55.8)),
    (3.053, 0.431, None),
    (34.515, 0.354, (1.544, 55.9)),  # 10
    (-3.328, 0.713, None),
    (-1.153, 0.562, (1.583, 30.2)),
    (-1.757, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.338, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.16893, 1.1604e-02, -5.4101e-03, 3.7435e-02, -4.4881e-02, 2.3439e-02, 7.8203e-09),
    3: (-84.771, 7.2658e-03, 1.2022e-01, -2.0016e-01, 1.9638e-01, -8.0749e-02, 0.0),
    4: (33.006, -1.1384e-01, 3.1013e-01, -3.6324e-01, 3.2472e-01, -1.631e-01, 0.0),
    5: (0.31298, -1.3817e-01, 4.0136e-01, -4.9512e-01, 1.0291e+00, -6.9173e-01, 0.0),
    6: (-90.0, 5.5111e-02, 1.1259e-01, -4.2268e-02, 1.414e-01, 3.7814e-02, -1.7753e-01),
    7: (38.719, 1.1133e-01, 1.3082e-01, -3.666e-01, 3.8664e-01, -2.2648e-01, -1.4794e-08),
    8: (-51.077, -1.292e-02, 1.4081e-02, -3.6309e-02, -1.6925e-02, 3.6746e-03, -1.1429e-03),
    9: (-8.6335, -1.2607e-02, -1.024e-02, 7.2976e-04, -3.4278e-03, 5.262e-03, -2.4013e-04),
    10: (-1.0, -1.4802e-02, -1.1592e-01, 7.9716e-02, -3.2911e-02, 0.0, 0.0),
    11: (-1.3153, 4.1599e-02, -1.0045e-01, 9.6152e-02, -3.6752e-02, 0.0, 0.0),
    12: (-2.6671, -2.7281e-01, 3.4374e-01, -1.7026e-01, 4.1086e-02, -3.9531e-03, -3.843e-05),
    13: (-4.6271, -3.0965e-01, 2.8242e-01, -1.3277e-01, 3.5383e-02, -5.4164e-03, 3.856e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726858B2/embodiment-6")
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
