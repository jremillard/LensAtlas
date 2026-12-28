"""US11644651B2/embodiment-3: miniature camera lens, 8 elements, 8.5 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 8.5 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.524, None),  # 1
    (6.663, 1.5, (1.66, 20.4)),
    (-10.629, 0.492, None),
    (-13.687, 0.548, (1.587, 28.3)),
    (2.1, 4.144, None),  # 5
    (3.245, 1.05, (1.544, 56)),
    (-5.84, -0.13, None),
    (INF, 0.193, None),  # 8: stop
    (-7.086, 0.571, (1.639, 23.5)),
    (9.458, 0.172, None),  # 10
    (7.976, 0.868, (1.804, 46.6)),
    (-200.0, 2.536, None),
    (-9.026, 0.32, (1.669, 19.5)),
    (-10.269, 0.171, None),
    (-4.372, 0.32, (1.544, 56)),  # 15
    (-23.212, 2.047, None),
    (16.97, 0.8, (1.669, 19.5)),
    (-11.465, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.675, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.1935, 4.4154e-03, -3.8619e-04, 3.7519e-05, 6.4082e-05, -1.7463e-05, 1.7042e-06, 0.0),
    3: (-20.612, 2.0388e-02, -1.0507e-02, 4.4353e-03, -9.6337e-04, 7.9005e-05, 3.0152e-06, 0.0),
    4: (17.056, -3.0966e-02, -4.5733e-03, 1.0856e-02, -5.3912e-03, 1.2284e-03, -1.0865e-04, 0.0),
    5: (-5.4098, -8.9774e-03, -5.9679e-03, 1.0058e-02, -5.4907e-03, 1.4205e-03, -1.4464e-04, 0.0),
    6: (-11.537, 3.8911e-02, -1.7419e-02, 7.5638e-03, -2.8366e-03, 6.8549e-04, -8.349e-05, 0.0),
    7: (0.0, 2.7193e-02, -2.2117e-02, 1.1673e-02, -3.5164e-03, 4.7226e-04, -2.645e-05, 0.0),
    9: (0.0, 4.622e-02, -2.6525e-02, 1.3811e-02, -3.9519e-03, 4.362e-04, 0.0, 0.0),
    10: (0.0, 2.7976e-02, -6.5608e-03, 3.5088e-03, -1.0811e-03, 1.28e-04, 0.0, 0.0),
    13: (17.955, -2.3108e-02, 7.2911e-03, 1.0106e-02, -5.9084e-03, 1.4204e-03, -1.7231e-04, 1.1451e-05),
    14: (0.0, -1.2458e-02, -1.2726e-02, 1.8896e-02, -6.4197e-03, 7.4963e-04, 0.0, 0.0),
    15: (0.0, 1.0722e-01, -9.0478e-02, 4.0764e-02, -9.7072e-03, 9.44e-04, 0.0, 0.0),
    16: (-41.464, 8.6139e-02, -5.613e-02, 1.7426e-02, -1.8728e-03, -3.9848e-04, 1.2278e-04, -7.8019e-06),
    17: (-21.318, 5.244e-03, -1.4389e-03, 8.7371e-05, 2.5108e-05, -1.2739e-05, 1.952e-06, -1.4324e-07),
    18: (0.0, 4.4501e-03, -1.2751e-03, 1.0078e-04, -8.733e-06, 7.7728e-09, -1.3898e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11644651B2/embodiment-3")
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
