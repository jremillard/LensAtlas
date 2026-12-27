"""US10935760B2/embodiment-5: miniature camera lens, 7 elements, 5.46 mm, f/1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.46 / 1.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.64, None),  # 1: stop
    (2.003, 0.904, (1.545, 56.1)),
    (-62.263, 0.1, None),
    (-13.759, 0.3, (1.65, 21.5)),
    (INF, 0.12, None),  # 5
    (-26.424, 0.26, (1.634, 23.8)),
    (6.614, 0.171, None),
    (INF, 0.175, None),
    (9.079, 0.259, (1.614, 26)),
    (8.392, 0.17, None),  # 10
    (-35.007, 0.397, (1.614, 26)),
    (-46.512, 0.655, None),
    (4.151, 1.181, (1.544, 56)),
    (17.09, 0.789, None),
    (305.522, 0.286, (1.534, 55.9)),  # 15
    (2.794, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.4024, 6.6901e-03, -1.0856e-04, 6.943e-03, -8.4841e-03, 4.7086e-03, -1.0739e-03, 0.0, 0.0, 0.0),
    3: (-90.0, 1.0874e-02, 1.6989e-03, -6.5398e-03, 3.4987e-03, -8.9004e-04, 0.0, 0.0, 0.0, 0.0),
    4: (56.625, 2.0164e-02, 1.206e-02, -2.1549e-02, 2.0793e-02, -8.4736e-03, 1.5531e-03, 0.0, 0.0, 0.0),
    5: (-89.673, 2.7466e-03, 4.9774e-03, 2.9501e-03, 1.6414e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (86.446, -2.6789e-03, 3.6449e-03, 2.0751e-03, -1.7236e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-81.532, 5.036e-02, -4.1633e-02, 5.5872e-02, -5.5901e-02, 2.9556e-02, -7.5092e-03, 0.0, 0.0, 0.0),
    9: (48.247, -9.4499e-02, 9.4039e-02, -2.3146e-01, 2.3066e-01, -1.3042e-01, 2.9483e-02, 0.0, 0.0, 0.0),
    10: (32.666, -1.3917e-01, 1.6259e-01, -2.3605e-01, 1.726e-01, -7.4892e-02, 1.5552e-02, 0.0, 0.0, 0.0),
    11: (-90.0, -1.6257e-01, 1.7379e-01, -1.1078e-01, 3.0315e-02, 1.9665e-03, -1.9845e-03, 0.0, 0.0, 0.0),
    12: (-90.0, -1.2681e-01, 1.0917e-01, -6.6229e-02, 3.4898e-02, -1.292e-02, 2.6314e-03, -2.2395e-04, 0.0, 0.0),
    13: (-0.77591, -5.4432e-02, 2.3385e-02, -1.2143e-02, 5.2551e-03, -1.6662e-03, 3.4613e-04, -4.3747e-05, 3.0339e-06, -8.8117e-08),
    14: (-35.813, -1.4367e-02, 2.0621e-03, -5.3644e-04, 3.4332e-04, -1.3056e-04, 2.6793e-05, -3.2208e-06, 2.119e-07, -5.7796e-09),
    15: (90.0, -1.6031e-01, 7.8135e-02, -2.5667e-02, 6.1994e-03, -1.0266e-03, 1.0959e-04, -7.14e-06, 2.5772e-07, -3.9519e-09),
    16: (-16.265, -7.6535e-02, 3.0466e-02, -8.633e-03, 1.7305e-03, -2.5029e-04, 2.566e-05, -1.7347e-06, 6.7763e-08, -1.1403e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-5")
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
