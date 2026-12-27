"""US10948690B2/embodiment-5: miniature camera lens, 5 elements, 6.88 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.88 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.525, None),  # 1: stop
    (1.653, 1.014, (1.534, 55.9)),
    (-2.43, 0.049, None),
    (-2.111, 0.582, (1.671, 19.3)),
    (-2.378, 0.054, None),  # 5
    (-2.829, 0.2, (1.555, 45.2)),
    (2.42, 0.102, None),
    (INF, 0.21, None),
    (2.489, 0.2, (1.544, 56)),
    (2.09, 2.313, None),  # 10
    (-3.115, 0.626, (1.544, 56)),
    (-7.26, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.31237, 7.8795e-04, 1.0928e-02, -2.4341e-02, 2.4415e-02, -1.4053e-02, 3.3155e-03, -4.4638e-04, 0.0, 0.0),
    3: (-9.3145, 1.6224e-01, -4.1044e-01, 6.8126e-01, -6.6467e-01, 3.5886e-01, -9.7094e-02, 9.552e-03, 0.0, 0.0),
    4: (-1.9318, 2.6946e-01, -5.3959e-01, 8.8886e-01, -8.8329e-01, 4.9024e-01, -1.3396e-01, 1.2455e-02, 0.0, 0.0),
    5: (2.4745, 4.4569e-01, -1.099e+00, 2.5266e+00, -3.3733e+00, 2.6153e+00, -1.1014e+00, 2.0593e-01, 0.0, 0.0),
    6: (4.3119, 2.1566e-01, -5.7117e-01, 1.9135e+00, -3.1538e+00, 2.9315e+00, -1.4824e+00, 3.4829e-01, 0.0, 0.0),
    7: (-39.409, -1.3205e-01, 2.8075e-01, -2.6649e-01, -1.7721e-01, 5.351e-01, -4.1897e-01, 1.2482e-01, 0.0, 0.0),
    9: (-67.604, -9.0833e-02, -1.4135e+00, 4.5364e+00, -9.0714e+00, 1.0955e+01, -7.4101e+00, 2.1105e+00, 0.0, 0.0),
    10: (-28.386, 2.4297e-02, -7.0081e-01, 1.9131e+00, -2.9081e+00, 2.7737e+00, -1.4857e+00, 3.3777e-01, 0.0, 0.0),
    11: (-12.827, -1.3738e-01, 1.9442e-01, -2.2968e-01, 1.7356e-01, -8.3729e-02, 2.592e-02, -5.0099e-03, 5.5321e-04, -2.6719e-05),
    12: (-65.608, -2.2655e-01, 2.9188e-01, -2.7649e-01, 1.6632e-01, -6.4706e-02, 1.6307e-02, -2.5751e-03, 2.312e-04, -8.9577e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948690B2/embodiment-5")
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
