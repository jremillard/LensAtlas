"""US12416790B2/embodiment-2: miniature camera lens, 5 elements, 2.83 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.83 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.114, None),  # 1: stop
    (1.2359, 0.383, (1.545, 56.1)),
    (3.0753, 0.092, None),
    (4.1601, 0.19, (1.669, 19.5)),
    (2.7901, 0.101, None),  # 5
    (INF, 0.072, None),
    (374.8768, 0.255, (1.544, 56)),
    (-4.5393, 0.534, None),
    (8.9767, 0.33, (1.669, 19.5)),
    (2.6431, 0.097, None),  # 10
    (0.7105, 0.447, (1.534, 55.9)),
    (0.6843, 0.396, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.786352, 9.72358347e-03, 2.99749527e-01, -1.63459323e+00, 3.65548863e+00, -3.69342987e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-12.3853, -1.93354403e-01, -8.3880557e-01, 6.54569973e+00, -3.26796175e+01, 7.61084436e+01, -5.97869059e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (13.7504, -5.43876321e-01, 8.0143087e-01, -4.62577299e+00, 2.18109889e+01, -6.61232543e+01, 1.37970608e+02, -1.15192637e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.9876, -2.74905766e-01, 2.28570743e-01, 1.66807496e+00, -5.62363823e+00, 8.96040101e+00, -4.38068376e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-90.0, -1.11628353e-01, -1.58384666e+00, 1.1861573e+01, -4.50363462e+01, 9.8878424e+01, -1.13443523e+02, 4.99911592e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-9.72661, -5.1620918e-03, -2.02112953e+00, 1.14763018e+01, -3.79876262e+01, 7.98762048e+01, -9.95718766e+01, 6.71778854e+01, -1.89038614e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-71.5501, 5.4180381e-01, -2.16892036e+00, 5.97119563e+00, -1.3731107e+01, 2.19745562e+01, -2.29243631e+01, 1.51150503e+01, -6.08792725e+00, 1.40222443e+00, -1.58313312e-01, 5.47083117e-03, 0.0, 0.0),
    10: (-73.3117, -9.28261798e-02, 1.45727782e+00, -5.1424699e+00, 8.91847473e+00, -9.57654194e+00, 6.85324213e+00, -3.34113607e+00, 1.09776789e+00, -2.32204932e-01, 2.84671652e-02, -1.53189207e-03, 0.0, 0.0),
    11: (-3.69474, -1.05106108e+00, 2.54462912e+00, -4.57066133e+00, 5.27830277e+00, -3.98029062e+00, 2.03551533e+00, -7.22661913e-01, 1.78995144e-01, -3.04389376e-02, 3.39473589e-03, -2.23886412e-04, 6.62118525e-06, 0.0),
    12: (-2.67756, -7.5607577e-01, 1.48492816e+00, -2.23919253e+00, 2.39057992e+00, -1.79920961e+00, 9.6745373e-01, -3.75355724e-01, 1.05188332e-01, -2.10703068e-02, 2.93823411e-03, -2.70569679e-04, 1.47667494e-05, -3.61146845e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12416790B2/embodiment-2")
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
