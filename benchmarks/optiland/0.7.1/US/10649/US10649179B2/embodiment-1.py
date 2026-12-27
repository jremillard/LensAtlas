"""US10649179B2/embodiment-1: wide-angle lens, 6 elements, 1.91 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.91 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.623, 0.28, (1.545, 56)),  # 1
    (2.208, 0.471, None),
    (INF, -0.093, None),
    (1.074, 0.28, (1.634, 23.8)),
    (0.907, 0.246, None),  # 5
    (INF, 0.002, None),  # 6: stop
    (4.978, 0.448, (1.544, 56)),
    (-2.361, 0.005, None),
    (INF, 0.104, None),
    (1.888, 0.513, (1.544, 56)),  # 10
    (-1.858, 0.431, None),
    (-0.688, 0.27, (1.669, 19.5)),
    (-1.292, 0.03, None),
    (1.293, 0.91, (1.544, 56)),
    (1.428, 0.35, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 4.6522e-01, -5.0741e-01, 3.828e-01, -1.8927e-01, 5.4102e-02, -6.4451e-03, 0.0),
    2: (-48.546, 1.1387e+00, -1.1767e+00, 1.2389e+00, -7.4276e-01, 9.942e-02, 3.0359e-02, 0.0),
    4: (-0.29821, -2.4394e-01, 2.187e-01, -2.681e+00, 4.8506e+00, -4.3633e+00, 1.523e+00, 0.0),
    5: (-2.2154, 5.834e-02, 2.761e-01, -1.617e+00, 2.6706e+00, 9.6354e+00, 0.0, 0.0),
    7: (-1.0, -1.8625e-01, 2.9922e-04, -3.922e-01, 1.819e+00, -4.5406e+00, 0.0, 0.0),
    8: (-7.0937, -1.2218e+00, 3.0948e+00, -9.7931e+00, 1.9493e+01, -2.0518e+01, 0.0, 0.0),
    10: (-60.99, -6.7874e-02, -1.8766e+00, 8.3722e+00, -2.2107e+01, 3.7683e+01, -3.3549e+01, 0.0),
    11: (-27.973, -6.5358e-01, 8.6458e-01, -1.8613e+00, 3.2712e+00, -1.2743e+00, -2.3014e+00, 0.0),
    12: (-3.8536, 4.5572e-01, -3.1121e+00, 9.1246e+00, -1.2546e+01, 8.5309e+00, -2.4861e+00, 0.0),
    13: (-4.2189, 5.9751e-01, -1.7526e+00, 3.4447e+00, -3.5792e+00, 1.9905e+00, -5.6417e-01, 6.3808e-02),
    14: (-10.946, -1.3977e-01, 1.1546e-01, -1.1734e-01, 9.1784e-02, -3.9262e-02, 8.1662e-03, -6.8025e-04),
    15: (-13.814, -5.0854e-02, 3.866e-02, -4.0656e-02, 2.3122e-02, -7.4847e-03, 1.3352e-03, -1.0438e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10649179B2/embodiment-1")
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
