"""US12493168B2/embodiment-1: miniature camera lens, 7 elements, 2.08 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.08 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.3703, 1.0, (1.804, 46.6)),  # 1
    (6.1089, 3.57, None),
    (43.1572, 0.7, (1.544, 56)),
    (4.0082, 2.096, None),
    (8.764, 1.002, (1.669, 19.5)),  # 5
    (21.2766, 0.818, None),
    (INF, 7.158, (1.847, 23.8)),
    (INF, 0.27, None),
    (INF, -0.17, None),  # 9: stop
    (7.0835, 0.783, (1.589, 61.2)),  # 10
    (-6.5959, 0.131, None),
    (4.5308, 0.454, (1.66, 20.4)),
    (2.2352, 0.139, None),
    (3.6155, 2.007, (1.544, 56)),
    (-4.9979, 1.228, None),  # 15
    (INF, 1.2, None),
    (-36.4854, 0.55, (1.639, 23.5)),
    (6.4482, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.379, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    3: (28.0676, 4.801501e-03, -8.643145e-04, 7.236825e-05, -3.398618e-06, 9.434503e-08, -1.450213e-09, 9.59269e-12, 0.0, 0.0, 0.0, 0.0),
    4: (-0.0732757, 5.710064e-03, -8.141392e-04, -9.471533e-06, -1.489648e-06, 1.236751e-06, -1.15832e-07, 3.463015e-09, 0.0, 0.0, 0.0, 0.0),
    5: (-8.67237, 1.129496e-03, 3.673942e-04, -2.309655e-04, 2.056224e-05, -1.816893e-07, -7.476004e-08, 4.721764e-09, -9.027795e-11, 0.0, 0.0, 0.0),
    6: (-99.0, 1.357507e-03, 5.895701e-04, -4.107635e-04, 8.127508e-05, -9.610297e-06, 7.450553e-07, -3.450231e-08, 7.245289e-10, 0.0, 0.0, 0.0),
    10: (-3.58173, 3.797329e-03, -6.632255e-04, 2.105273e-04, -1.411045e-05, 3.991252e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (5.96796, 1.345633e-02, -4.206753e-03, 1.262918e-03, -1.569049e-04, 9.986004e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-6.14472, -2.512962e-02, 1.113111e-02, -7.142667e-03, 2.779388e-03, -6.782113e-04, 9.787941e-05, -7.417862e-06, 0.0, 0.0, 0.0, 0.0),
    13: (-0.0980446, -6.681892e-02, 3.003628e-02, -1.601651e-02, 5.289213e-03, -1.182371e-03, 1.717607e-04, -1.474455e-05, 4.9157e-07, 0.0, 0.0, 0.0),
    14: (-0.312125, -1.876437e-02, 9.912977e-03, -3.086398e-03, -8.550109e-05, 2.366262e-04, -4.385332e-05, 2.463487e-06, 1.352659e-08, 0.0, 0.0, 0.0),
    15: (0.3904, -3.484088e-03, 4.700183e-04, -4.945859e-04, 3.486e-04, -1.356698e-04, 3.186612e-05, -4.101753e-06, 2.49317e-07, 0.0, 0.0, 0.0),
    17: (-92.4857, -3.846538e-02, -9.965871e-04, 1.793441e-03, 6.181124e-04, -1.060542e-03, 5.183554e-04, -1.37365e-04, 2.171585e-05, -2.019606e-06, 9.978214e-08, -1.933794e-09),
    18: (1.61278, -2.593592e-02, -4.736738e-03, 6.609188e-03, -3.356837e-03, 1.073998e-03, -2.367149e-04, 3.670165e-05, -3.945244e-06, 2.801466e-07, -1.181128e-08, 2.237213e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 10, 5: 12, 6: 14, 7: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12493168B2/embodiment-1")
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
