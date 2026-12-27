"""US9279960B2/embodiment-1: miniature camera lens, 6 elements, 4.06 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.06 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.313, None),  # 1: stop
    (1.604, 0.623, (1.544, 55.9)),
    (-90.994, 0.053, None),
    (3.931, 0.22, (1.65, 21.5)),
    (1.859, 0.638, None),  # 5
    (76.158, 0.263, (1.65, 21.5)),
    (35.815, 0.247, None),
    (-2.427, 0.373, (1.544, 55.9)),
    (-2.682, 0.05, None),
    (-62.651, 0.66, (1.544, 55.9)),  # 10
    (-46.904, 0.05, None),
    (1.469, 0.8, (1.535, 55.7)),
    (1.314, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.259, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.89864, -2.4137e-02, -2.9517e-02, 5.0387e-02, -1.5664e-01, 1.6846e-01, -8.1861e-02, 0.0),
    3: (-1.0, -9.207e-03, 4.9862e-02, -1.7101e-02, -1.3246e-01, 1.6661e-01, -7.1093e-02, 0.0),
    4: (-1.0, -7.9791e-02, 1.358e-01, -3.4163e-03, -2.2636e-01, 2.5327e-01, -8.6633e-02, 0.0),
    5: (-3.1321, -1.3593e-02, 8.9677e-02, 7.3806e-02, -2.1878e-01, 1.9017e-01, -3.6292e-02, 0.0),
    6: (-1.0, -8.8211e-02, -1.5335e-01, 3.2134e-01, -5.6909e-01, 5.0951e-01, -1.6958e-01, -6.7115e-03),
    7: (1.0, -3.6767e-02, -1.625e-01, 2.597e-01, -3.0285e-01, 2.0852e-01, -6.7254e-02, 8.0234e-03),
    8: (-8.7444, -1.0728e-01, 9.9985e-02, -3.927e-02, 8.8434e-03, -3.8398e-04, -1.2074e-04, 0.0),
    9: (0.45978, -1.0598e-01, 1.4312e-01, -1.5231e-01, 1.3031e-01, -5.8127e-02, 1.1923e-02, -8.6018e-04),
    10: (3.0, 1.2833e-01, -1.6547e-01, 1.0632e-01, -4.7777e-02, 1.2578e-02, -1.361e-03, 0.0),
    11: (1.8346, 3.4333e-02, -2.8216e-02, -9.0163e-03, 1.2159e-02, -4.9504e-03, 9.7256e-04, -7.5608e-05),
    12: (-5.766, -7.6475e-02, -1.2132e-02, 1.6196e-02, -4.5786e-03, 6.2229e-04, -4.2178e-05, 1.1379e-06),
    13: (-3.105, -8.5138e-02, 2.7223e-02, -7.463e-03, 1.6209e-03, -2.3123e-04, 1.7864e-05, -5.5815e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9279960B2/embodiment-1")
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
