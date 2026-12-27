"""US11215798B2/embodiment-5: miniature camera lens, 6 elements, 3.79 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (2.004, 0.844, (1.545, 56.1)),
    (-4.563, 0.063, None),
    (200.0, 0.21, (1.669, 19.5)),
    (4.07, 0.18, None),  # 5
    (INF, 0.057, None),
    (4.35, 0.24, (1.565, 33.8)),
    (4.271, 0.312, None),
    (-1.791, 0.31, (1.669, 19.5)),
    (-2.066, 0.03, None),  # 10
    (1.418, 0.371, (1.544, 56)),
    (1.92, 0.672, None),
    (-100.0, 0.368, (1.534, 55.9)),
    (2.232, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.145, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-15.496, 1.8357e-01, -3.5294e-01, 4.2154e-01, -4.7411e-01, 2.916e-01, -7.7511e-02, 0.0, 0.0, 0.0),
    3: (-55.585, -1.4801e-01, 9.7138e-02, -4.4872e-01, 9.3516e-01, -8.7037e-01, 3.0741e-01, 0.0, 0.0, 0.0),
    4: (90.0, 8.7412e-02, 1.7267e-01, -8.8701e-01, 1.6434e+00, -1.2929e+00, 3.8418e-01, 0.0, 0.0, 0.0),
    5: (-12.264, 8.8556e-02, 2.0865e-01, -4.6652e-01, 3.1536e-01, 1.4248e-01, -1.3808e-01, 0.0, 0.0, 0.0),
    7: (8.571, -2.3534e-01, -3.4314e-01, 1.6533e+00, -2.9072e+00, 2.4479e+00, -7.2029e-01, 0.0, 0.0, 0.0),
    8: (2.1263, -3.1099e-02, -8.1851e-01, 2.2779e+00, -3.8957e+00, 4.0985e+00, -2.4906e+00, 7.2004e-01, 0.0, 0.0),
    9: (-7.2602, 6.0771e-01, -1.34e+00, 1.5904e+00, -1.1342e+00, 2.0114e-01, 1.3908e-01, -5.4312e-02, 0.0, 0.0),
    10: (-13.595, 3.6393e-01, -9.486e-01, 1.3402e+00, -1.1594e+00, 5.2802e-01, -1.0628e-01, 5.8347e-03, 0.0, 0.0),
    11: (-1.1865, -8.4673e-02, -3.917e-01, 7.4002e-01, -1.0018e+00, 9.1434e-01, -5.1212e-01, 1.5031e-01, -1.563e-02, -6.3808e-04),
    12: (-18.425, 1.7458e-01, -3.6362e-01, 2.2311e-01, -3.642e-02, -3.7963e-02, 2.6861e-02, -7.3716e-03, 9.2674e-04, -4.2823e-05),
    13: (-99.0, -2.0551e-01, 5.6991e-02, -4.3622e-03, 3.1197e-03, -1.8584e-03, 4.1316e-04, -4.0515e-05, 1.4787e-06, 0.0),
    14: (-0.45671, -2.613e-01, 1.424e-01, -8.7934e-02, 4.5044e-02, -1.5301e-02, 3.237e-03, -4.1329e-04, 2.9383e-05, -8.9869e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215798B2/embodiment-5")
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
