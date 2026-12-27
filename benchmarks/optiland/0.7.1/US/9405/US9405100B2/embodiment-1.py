"""US9405100B2/embodiment-1: miniature camera lens, 6 elements, 4.14 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.14 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.283, None),  # 1: stop
    (1.688, 0.523, (1.544, 55.9)),
    (47.745, 0.036, None),
    (3.044, 0.24, (1.64, 23.3)),
    (1.685, 0.38, None),  # 5
    (7.907, 0.274, (1.544, 55.9)),
    (4.945, 0.186, None),
    (-205.4, 0.36, (1.544, 55.9)),
    (-2.494, 0.347, None),
    (-0.818, 0.3, (1.64, 23.3)),  # 10
    (-1.15, 0.072, None),
    (2.293, 1.229, (1.544, 55.9)),
    (1.946, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.449, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18655, -6.1899e-04, 2.8358e-02, -5.0099e-02, -3.4127e-03, 9.9599e-02, -7.7512e-02, 0.0),
    3: (5.0, -4.5527e-02, 1.262e-01, -1.0849e-01, -1.1151e-02, 4.2875e-02, -3.6527e-02, 0.0),
    4: (-20.784, -7.1197e-02, 1.267e-01, -3.6051e-02, -1.2216e-01, 4.4865e-02, 1.5158e-02, 0.0),
    5: (-5.0621, 2.5381e-03, 4.21e-02, 9.4901e-02, -2.287e-01, 1.5329e-01, -2.4257e-02, 0.0),
    6: (0.0, -7.0538e-02, -4.2775e-02, 6.0982e-02, -4.2446e-02, -4.0004e-11, 0.0, 0.0),
    7: (0.0, -7.8575e-02, -1.0851e-02, -2.6489e-02, 1.4271e-03, -2.6097e-10, 0.0, 0.0),
    8: (-40.0, -9.716e-02, -5.6079e-03, 6.676e-03, -3.656e-02, -8.1389e-03, 9.1601e-02, -4.847e-02),
    9: (1.6416, -4.3991e-02, -1.7664e-02, 2.7241e-02, 3.6468e-02, -3.5812e-03, -6.5876e-03, 0.0),
    10: (-3.7855, -4.9566e-02, -1.4184e-02, 1.2088e-01, -5.2829e-02, -1.0632e-02, 4.8246e-03, 4.011e-04),
    11: (-0.81718, 1.3509e-01, -3.7856e-02, 1.7679e-02, 8.4334e-03, -3.2045e-03, -2.5396e-03, 8.1636e-04),
    12: (-31.624, -1.2831e-01, 7.0118e-02, -4.1873e-02, 2.0999e-02, -5.8979e-03, 8.2208e-04, -4.4862e-05),
    13: (-9.1133, -5.1858e-02, 2.0398e-02, -8.2739e-03, 2.2506e-03, -3.8544e-04, 3.6567e-05, -1.4339e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-1")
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
