"""US12001082B2/embodiment-11: miniature camera lens, 8 elements, 3.98 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.98 / 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.906, 0.324, (1.53, 55.8)),  # 1
    (2.733, 0.288, None),
    (INF, -0.25, None),  # 3: stop
    (2.737, 0.532, (1.535, 56.3)),
    (9.751, 0.057, None),  # 5
    (14.266, 0.23, (1.671, 19.5)),
    (4.525, 0.175, None),
    (2.631, 0.357, (1.544, 56)),
    (6.463, -0.027, None),
    (INF, 0.378, None),  # 10
    (-18.515, 0.3, (1.66, 20.4)),
    (10.669, 0.077, None),
    (-4.463, 0.51, (1.544, 56)),
    (-1.56, 0.087, None),
    (-886.211, 0.409, (1.66, 20.4)),  # 15
    (-61.679, 0.36, None),
    (4.264, 0.344, (1.535, 56.3)),
    (1.176, 0.4, None),
    (INF, 0.21, (1.544, 56)),
    (INF, 0.32, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.622, -7.0102e-03, -5.5833e-03, -2.5414e-02, 2.381e-02, -1.2296e-02, 2.4722e-03, 0.0, 0.0, 0.0),
    2: (-1.1154, 4.8963e-02, -2.7855e-01, 3.539e-01, -1.8535e-01, 3.4566e-02, 0.0, 0.0, 0.0, 0.0),
    4: (2.0715, 4.8635e-02, -2.6057e-01, 3.4112e-01, -1.7028e-01, 2.8099e-02, 0.0, 0.0, 0.0, 0.0),
    5: (53.216, 3.6335e-02, -2.0181e-01, 1.8333e-01, -7.1143e-02, 9.0012e-03, 0.0, 0.0, 0.0, 0.0),
    6: (74.686, 8.8965e-03, -1.3695e-01, 1.7252e-01, -8.5806e-02, 1.9841e-02, -3.708e-04, 0.0, 0.0, 0.0),
    7: (-20.955, -3.0694e-02, 1.5561e-03, 4.8772e-02, -3.1655e-02, 1.5027e-03, 6.2432e-03, 0.0, 0.0, 0.0),
    8: (-12.251, 1.2946e-02, -3.084e-02, -4.4962e-02, 6.9357e-02, -6.4515e-02, 2.4185e-02, 0.0, 0.0, 0.0),
    9: (-0.82246, -1.8018e-02, -1.7519e-02, -3.39e-02, 2.1435e-02, -2.1916e-02, 8.6847e-03, 0.0, 0.0, 0.0),
    11: (42.796, -2.228e-01, 2.3945e-01, -5.3789e-01, 6.9227e-01, -4.7473e-01, 1.4839e-01, -1.4158e-02, 0.0, 0.0),
    12: (38.977, -3.4769e-01, 9.4056e-01, -2.0253e+00, 2.2819e+00, -1.3702e+00, 4.1327e-01, -4.8576e-02, 0.0, 0.0),
    13: (9.2837, -2.0181e-01, 1.1466e+00, -2.5879e+00, 2.9627e+00, -1.832e+00, 5.8001e-01, -7.3179e-02, 0.0, 0.0),
    14: (-0.90251, 1.8893e-01, -3.493e-01, 3.3559e-01, -1.4887e-01, 3.6933e-03, 1.8131e-02, -3.9946e-03, 0.0, 0.0),
    15: (90.0, 2.6141e-01, -6.2028e-01, 7.3115e-01, -5.9334e-01, 3.218e-01, -1.1344e-01, 2.3298e-02, -2.1203e-03, 5.4327e-06),
    16: (-90.0, 1.2168e-01, -2.0132e-01, 1.4629e-01, -7.0598e-02, 2.0528e-02, -3.1916e-03, 2.027e-04, 0.0, 0.0),
    17: (-4.6272, -4.411e-01, 3.5232e-01, -1.9124e-01, 5.6078e-02, -2.0232e-03, -3.65e-03, 1.066e-03, -1.2429e-04, 2.0448e-07),
    18: (-6.8156, -1.8251e-01, 1.2979e-01, -6.2378e-02, 1.822e-02, -2.8624e-03, 1.2493e-04, 2.9463e-05, -4.6422e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12001082B2/embodiment-11")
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
