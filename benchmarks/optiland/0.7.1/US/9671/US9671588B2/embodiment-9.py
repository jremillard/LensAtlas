"""US9671588B2/embodiment-9: miniature camera lens, 6 elements, 3.62 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.62 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.747, 0.26, (1.633, 23.4)),
    (1.419, 0.117, None),
    (2.225, 0.622, (1.544, 55.9)),
    (-4.663, 0.088, None),  # 5
    (4.938, 0.25, (1.633, 23.4)),
    (2.289, 0.306, None),
    (5.05, 0.325, (1.583, 30.2)),
    (3.549, 0.389, None),
    (INF, 0.729, (1.544, 55.9)),  # 10
    (-1.157, 0.053, None),
    (1.924, 0.449, (1.544, 55.9)),
    (0.733, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.485, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5406, -5.9518e-02, 5.038e-03, -2.9733e-03, -1.3711e-02, -4.7003e-06, -4.8754e-07, -3.8986e-08),
    3: (-1.4741, -8.4009e-02, 1.301e-04, 1.3313e-02, -2.4812e-02, -1.8784e-06, -1.2373e-06, -2.5634e-08),
    4: (-6.9574, 3.8285e-02, -7.6756e-02, 4.9236e-02, -8.7498e-03, -7.1207e-07, 4.9004e-07, -2.4542e-07),
    5: (-90.0, -7.5145e-02, -1.0269e-01, 1.3593e-01, -3.4919e-02, 1.4858e-06, 2.0374e-06, 5.709e-07),
    6: (-77.354, 1.0508e-01, -4.1895e-01, 4.4191e-01, -1.8266e-01, 2.0534e-02, -3.296e-07, -6.8212e-07),
    7: (1.4291, -2.5999e-02, -1.4113e-01, 1.2966e-01, -4.2303e-02, 8.0679e-04, -1.5009e-04, 4.555e-07),
    8: (-90.0, -7.7485e-02, -2.2953e-02, 1.1669e-01, -1.6451e-01, 1.3794e-01, -5.4488e-02, 7.4997e-03),
    9: (-7.7593, -1.4523e-01, 2.172e-02, 5.1752e-02, -1.0054e-01, 7.7829e-02, -2.4154e-02, 2.3888e-03),
    10: (0.0, 9.3359e-02, -8.8561e-02, 4.2159e-02, -4.9625e-03, -8.1567e-03, 4.6838e-03, -8.586e-04),
    11: (-5.9615, -9.2801e-03, 2.084e-02, -1.7276e-02, 2.2422e-02, -1.1801e-02, 2.4895e-03, -1.8221e-04),
    12: (-0.46525, -2.5153e-01, 6.2415e-02, -5.0257e-03, 2.1098e-03, -1.3193e-03, 2.6217e-04, -1.7122e-05),
    13: (-3.6454, -1.1884e-01, 5.1561e-02, -1.6872e-02, 3.8037e-03, -5.5778e-04, 4.6576e-05, -1.6371e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671588B2/embodiment-9")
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
