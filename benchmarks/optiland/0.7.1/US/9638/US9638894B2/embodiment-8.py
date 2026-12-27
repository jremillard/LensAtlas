"""US9638894B2/embodiment-8: miniature camera lens, 5 elements, 3.47 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.47 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.242, None),  # 1: stop
    (1.366, 0.501, (1.542, 62.9)),
    (6.414, 0.052, None),
    (4.302, 0.2, (1.614, 25.6)),
    (2.131, 0.322, None),  # 5
    (13.3, 0.354, (1.535, 55.7)),
    (-39.899, 0.535, None),
    (89.18, 0.552, (1.634, 23.8)),
    (19.014, 0.05, None),
    (1.525, 0.673, (1.544, 55.9)),  # 10
    (1.3, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.343, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.16323, -1.0876e-02, -1.6451e-02, 2.6854e-01, -7.0693e-01, 1.9286e-01, 1.3079e+00, -1.2992e+00),
    3: (-71.612, -3.0852e-01, 1.2458e+00, -2.8584e+00, 4.2094e+00, -3.7157e+00, 5.6938e-01, 7.4126e-01),
    4: (-90.0, -4.129e-01, 1.811e+00, -4.23e+00, 6.5275e+00, -6.031e+00, 1.3732e+00, 1.0841e+00),
    5: (-32.346, 1.2667e-01, -8.557e-02, 1.0694e+00, -3.2633e+00, 5.1541e+00, -4.4698e+00, 1.8733e+00),
    6: (-54.791, -2.586e-01, 1.8464e-01, -6.6655e-01, 1.4453e+00, -1.6716e+00, 6.2891e-01, 3.7176e-01),
    7: (-1.0, -1.6939e-01, -1.8406e-01, 5.7553e-01, -1.2718e+00, 1.7996e+00, -1.4274e+00, 5.3128e-01),
    8: (-68.947, 1.7648e-01, -3.8679e-01, 3.6957e-01, -3.092e-01, 1.7369e-01, -6.6809e-02, 1.3231e-02),
    9: (-1.0, 2.9994e-02, -2.9738e-02, -2.0176e-02, 1.9483e-02, -7.411e-03, 1.5717e-03, -1.444e-04),
    10: (-1.547, -3.6316e-01, 1.7962e-01, -5.2579e-02, 1.0588e-02, -1.4414e-03, 1.1839e-04, -4.369e-06),
    11: (-1.633, -2.6163e-01, 1.4493e-01, -6.4763e-02, 1.9552e-02, -3.5678e-03, 3.5091e-04, -1.4142e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638894B2/embodiment-8")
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
