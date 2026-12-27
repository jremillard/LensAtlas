"""US9823449B1/embodiment-6: miniature camera lens, 5 elements, 6.17 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.17 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.36, 1.0, (1.515, 57)),  # 1
    (-4.36, 0.07, None),
    (-4.99, 0.23, (1.615, 25)),
    (3.08, 0.28, None),
    (INF, 0.67, None),  # 5: stop
    (-15.46, 0.23, (1.545, 56)),
    (5.92, 0.88, None),
    (-4.27, 0.25, (1.545, 56)),
    (13.07, 0.14, None),
    (-14.18, 0.7, (1.633, 23)),  # 10
    (-5.89, 0.27, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.27, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.53027, 2.3168e-02, 9.7605e-03, 5.8968e-03, -6.2152e-04, 9.4988e-04, 9.0986e-04, 0.0),
    2: (8.0465, 1.0322e-01, -5.7069e-02, 4.8944e-02, -2.756e-02, 7.9354e-03, 0.0, 0.0),
    3: (-3.6678, 3.915e-02, 1.4266e-02, -1.5322e-02, 8.9285e-03, 5.1371e-04, 0.0, 0.0),
    4: (-10.0, 3.6327e-02, 8.9778e-02, 3.9098e-02, -1.4717e-01, 2.3847e-01, -9.3671e-03, 0.0),
    6: (25.0, -2.1361e-01, 1.4456e-01, -1.5225e-01, 9.3494e-02, -1.3986e-02, -7.6876e-02, 0.0),
    7: (-7.6578, -1.0391e-01, 1.8067e-01, -1.2057e-01, 1.2679e-01, -1.0262e-01, 2.7658e-02, 0.0),
    8: (-5.3862, -7.9725e-02, -9.3381e-02, 1.7037e-01, -1.0828e-01, 3.2398e-02, -3.7342e-03, 0.0),
    9: (49.983, -2.5713e-02, -8.2627e-02, 9.5184e-02, -5.7498e-02, 1.72e-02, -2.3202e-03, 4.1588e-05),
    10: (-30.0, 7.5982e-03, -3.4906e-03, 2.502e-04, -6.6709e-04, 1.0687e-04, 7.1233e-06, 0.0),
    11: (-20.0, -8.2762e-02, 2.9827e-02, -6.8419e-03, 1.2634e-03, -2.1925e-04, 1.6693e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823449B1/embodiment-6")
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
