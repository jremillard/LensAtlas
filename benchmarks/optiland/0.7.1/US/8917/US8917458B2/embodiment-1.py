"""US8917458B2/embodiment-1: miniature camera lens, 5 elements, 3.44 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.44 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.017, None),  # 1: stop
    (1.87071, 0.679, (1.544, 55.9)),
    (-6.4252, 0.164, None),
    (-42.5409, 0.262, (1.634, 23.8)),
    (2.72058, 0.271, None),  # 5
    (3.9885, 0.291, (1.634, 23.8)),
    (2.71123, 0.111, None),
    (3.8645, 1.311, (1.544, 55.9)),
    (-0.90317, 0.205, None),
    (-3.3276, 0.301, (1.535, 56.3)),  # 10
    (0.93097, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.099, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-10.0429, 1.72321e-01, -2.24392e-01, 2.12128e-01, -1.81962e-01, 3.40733e-02, -2.44759e-02),
    3: (-20.0, -5.12951e-02, -8.67835e-02, -9.7063e-03, 7.05506e-02, -8.40712e-02, 1.78455e-03),
    4: (3.0, -7.62866e-02, -1.30829e-01, 3.32345e-01, -6.83477e-01, 8.26478e-01, -3.8975e-01),
    5: (-5.58279, -5.31995e-02, -5.60765e-02, 1.7536e-01, -4.12145e-01, 3.859e-01, -1.45054e-01),
    6: (2.87778, -1.71858e-01, -1.06035e-01, 3.10811e-01, -3.88738e-01, 1.70125e-01, -7.99886e-03),
    7: (-8.48978, -1.51823e-01, -6.62594e-02, 1.29561e-01, -6.54373e-02, 4.65082e-02, -9.91422e-03),
    8: (-2.63497, -7.03184e-02, 4.72475e-02, -2.10209e-01, 3.04954e-01, -1.72037e-01, 3.43317e-02),
    9: (-4.96705, -7.44926e-02, 1.27054e-01, -1.28219e-01, 6.61213e-02, -1.69403e-02, 1.42253e-03),
    10: (0.84211, -3.45787e-02, -4.89525e-02, 3.42083e-02, -7.8788e-03, -1.75314e-03, 8.46837e-04),
    11: (-7.009, -8.74684e-02, 3.30658e-02, -1.08876e-02, 1.99356e-03, -2.30355e-04, 2.06918e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8917458B2/embodiment-1")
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
