"""US10203478B1/embodiment-3: miniature camera lens, 7 elements, 3.882 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.882 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (-14.628, 0.22, (1.651, 21.51)),
    (17.879, 0.025, None),
    (2.137, 0.472, (1.8208, 42.71)),
    (14.848, 0.508, None),  # 5
    (44.53, 0.21, (2.0018, 19.32)),
    (7.208, 0.102, None),
    (-14.579, 0.324, (1.6613, 20.37)),
    (-9.514, 0.466, None),
    (-2.85, 0.797, (1.5352, 56.09)),  # 10
    (-0.977, 0.03, None),
    (27.36, 0.553, (1.5352, 56.09)),
    (3.094, 0.05, None),
    (2.322, 0.32, (1.6713, 19.24)),
    (1.18, 0.716, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -9.1928e-03, 1.7427e-03, -6.0556e-03, -6.3675e-02, 6.0974e-02, 1.2675e-02, -2.236e-02),
    3: (-95.0, 4.4926e-02, -7.1779e-02, 2.1336e-02, -2.5285e-02, -4.5553e-02, 1.1637e-01, -5.6877e-02),
    4: (0.92251, 3.2003e-02, -5.8002e-02, 8.438e-02, -4.2713e-02, -6.5649e-02, 1.1541e-01, -4.1389e-02),
    5: (100.0, -2.6043e-02, 6.2526e-02, -9.4039e-02, 1.5439e-01, -3.1215e-02, -1.4544e-01, 1.2005e-01),
    6: (0.0, -9.5174e-02, -4.0956e-02, 5.1617e-02, -8.7066e-03, 6.5285e-03, 0.0, 0.0),
    7: (0.0, -3.4488e-02, -2.0784e-03, 2.3607e-02, -2.4986e-03, -7.2327e-03, 0.0, 0.0),
    8: (63.735, -2.527e-02, 6.0196e-02, 6.0045e-03, -1.8839e-02, 4.8746e-03, 6.8584e-03, -5.762e-03),
    9: (24.465, -5.9326e-02, 3.3134e-02, -7.9122e-03, 1.2209e-02, 2.9179e-03, -9.0096e-05, -3.8313e-04),
    10: (0.23698, 1.1326e-02, 1.6168e-02, 5.0076e-04, -1.679e-03, -3.4896e-04, 1.9092e-04, 4.8445e-06),
    11: (-3.1658, -5.6488e-02, 3.8829e-02, -4.5727e-03, -3.8673e-04, -6.9132e-05, -1.9955e-05, 1.0023e-05),
    12: (75.963, -5.8406e-03, -1.6088e-03, -2.625e-04, -4.352e-05, -1.0275e-05, 3.1298e-06, 3.2342e-07),
    13: (-16.741, -9.2844e-03, -1.7272e-03, 5.481e-05, -7.05e-05, 8.2537e-06, 1.3796e-06, -2.6133e-07),
    14: (-5.4499, -3.4162e-02, 3.6589e-03, -1.9802e-04, 2.3421e-05, 1.9332e-06, -4.3867e-07, -2.2218e-08),
    15: (-5.5765, -2.6931e-02, 3.4114e-03, -8.9425e-05, -1.5472e-05, 1.1541e-06, 1.4402e-07, -2.4269e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203478B1/embodiment-3")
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
