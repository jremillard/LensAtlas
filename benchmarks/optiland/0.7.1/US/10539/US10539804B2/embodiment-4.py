"""US10539804B2/embodiment-4: miniature camera lens, 5 elements, 3.49 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.49 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.255, None),  # 1: stop
    (1.423, 0.587, (1.545, 56.1)),
    (8.744, 0.049, None),
    (8.512, 0.22, (1.66, 20.4)),
    (3.004, 0.169, None),  # 5
    (INF, 0.162, None),
    (-73.466, 0.523, (1.544, 56)),
    (-100.0, 0.357, None),
    (87.853, 0.563, (1.544, 56)),
    (-1.108, 0.267, None),  # 10
    (-3.067, 0.34, (1.534, 55.9)),
    (1.302, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.258, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.18377, -1.5373e-02, 1.362e-01, -4.3499e-01, 6.2211e-01, -3.8754e-01, 0.0, 0.0),
    3: (20.125, -3.0395e-01, 6.8203e-01, -7.8626e-01, 1.7994e-01, 6.4466e-02, 0.0, 0.0),
    4: (-3.7459, -3.7053e-01, 1.1288e+00, -1.4182e+00, 7.0141e-01, -4.901e-02, 0.0, 0.0),
    5: (2.3442, -1.6078e-01, 6.6418e-01, -9.0459e-01, 7.3394e-01, -1.8177e-01, 0.0, 0.0),
    7: (0.0, -2.4321e-01, 3.2677e-02, 8.495e-02, -4.8979e-01, 4.3708e-01, 0.0, 0.0),
    8: (0.0, -1.8813e-01, -1.5778e-02, -6.7829e-02, 1.6563e-01, -1.8519e-01, 8.8241e-02, 0.0),
    9: (0.0, 1.9114e-02, -9.2318e-02, 6.7191e-02, -5.6716e-02, 2.8827e-02, -5.3565e-03, 3.8861e-04),
    10: (-0.80532, 3.6682e-01, -3.8632e-01, 3.3185e-01, -1.6217e-01, 4.4494e-02, -6.4742e-03, 1.048e-04),
    11: (-19.766, -1.0033e-01, -1.3491e-01, 1.8696e-01, -8.5802e-02, 1.9561e-02, -2.2529e-03, 0.0),
    12: (-7.6132, -1.2934e-01, 6.7047e-02, -2.7074e-02, 7.623e-03, -1.4189e-03, 1.5179e-04, -6.8293e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10539804B2/embodiment-4")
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
