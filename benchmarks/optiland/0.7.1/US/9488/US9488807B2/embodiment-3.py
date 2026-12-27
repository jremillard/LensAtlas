"""US9488807B2/embodiment-3: miniature camera lens, 5 elements, 5.45 mm, f/1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.45 / 1.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.07, None),  # 1: stop
    (2.442, 1.51, (1.537, 55.9)),
    (4.443, 0.233, None),
    (2.045, 0.33, (1.62, 23.5)),
    (2.197, 0.879, None),  # 5
    (-10.72, 1.139, (1.527, 55.7)),
    (-37.201, 0.128, None),
    (3.717, 0.902, (1.527, 55.7)),
    (-2.969, 0.3, None),
    (-2.459, 0.5, (1.527, 55.7)),  # 10
    (3.741, 0.5, None),
    (INF, 0.21, (1.51, 64.2)),
    (INF, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.371, 2.0309e-02, -2.0469e-03, 1.7347e-03, -7.6959e-04, 2.2949e-04, -3.8029e-05, 2.9263e-06),
    3: (4.3398, -5.0649e-02, 2.1852e-02, -1.3361e-02, 7.3493e-03, -2.9447e-03, 6.6558e-04, -6.4272e-05),
    4: (-3.641, -1.2833e-02, -2.1483e-02, 1.5626e-02, -9.1498e-03, 4.3285e-03, -1.1435e-03, 1.2298e-04),
    5: (-7.7684, 6.7234e-02, -7.8791e-02, 5.3846e-02, -2.7053e-02, 1.0232e-02, -2.4092e-03, 2.6812e-04),
    6: (44.941, -1.1898e-02, -9.2735e-03, 9.9434e-03, -1.0754e-02, 6.2428e-03, -1.8999e-03, 2.4168e-04),
    7: (89.396, -5.8788e-02, -2.5701e-02, 2.8007e-02, -1.1687e-02, 2.5544e-03, -2.7857e-04, 1.1983e-05),
    8: (1.0537, -2.9301e-02, -1.4375e-02, 1.2714e-03, 1.7448e-03, -6.1782e-04, 3.4756e-05, 4.7466e-06),
    9: (-0.37924, 1.0721e-01, -4.093e-02, -6.6595e-03, 8.1713e-03, -2.2679e-03, 2.7264e-04, -1.2051e-05),
    10: (-9.1585, -1.2796e-02, -2.8249e-02, 1.3599e-02, -2.3151e-03, 1.4788e-04, 1.5781e-06, -4.0095e-07),
    11: (-0.24833, -5.2774e-02, 7.3578e-03, 6.7106e-04, -4.399e-04, 6.875e-05, -5.0045e-06, 1.4718e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488807B2/embodiment-3")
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
