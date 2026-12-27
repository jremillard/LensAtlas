"""US9128266B2/embodiment-8: miniature camera lens, 5 elements, 2.37 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.37 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.383, 0.266, (1.544, 55.9)),  # 1
    (-9.587, 0.005, None),
    (INF, 0.098, None),  # 3: stop
    (14.954, 0.339, (1.544, 55.9)),
    (-6.685, 0.248, None),  # 5
    (-2.91, 0.2, (1.639, 23.5)),
    (-5.724, 0.133, None),
    (-1.633, 0.647, (1.544, 55.9)),
    (-1.235, 0.168, None),
    (0.807, 0.466, (1.535, 55.7)),  # 10
    (0.68, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.232, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.0, -2.7329e-02, 3.6983e-01, -3.3588e+00, 1.635e+01, -4.3217e+01, 6.2157e+01, -3.6719e+01),
    2: (-20.0, -3.1093e-02, 5.2314e-02, 1.3722e+00, -7.7021e+00, 2.6027e+01, -2.7983e+01, -6.939e+00),
    4: (50.0, -1.1187e-01, -7.0253e-02, 7.6147e-01, -7.654e+00, 2.214e+01, -2.6867e+01, 1.4223e+01),
    5: (16.192, -4.7102e-01, -3.6515e-01, 7.4113e-01, -5.1105e+00, 1.218e+01, -9.3783e+00, 1.5105e+00),
    6: (12.933, -5.8833e-01, -1.1431e+00, 3.0586e+00, -7.0121e+00, 2.5151e+01, -3.3297e+01, 1.4665e+01),
    7: (-15.115, -1.4365e-01, 6.8941e-01, -3.8592e+00, 8.8097e+00, -9.6441e+00, 4.54e+00, -3.3932e-01),
    8: (-3.7042, 3.1477e-01, 1.408e+00, -6.7517e+00, 1.2904e+01, -1.365e+01, 7.4571e+00, -1.5265e+00),
    9: (0.13121, -2.636e-01, 8.6391e-01, -6.4193e-01, 7.3572e-02, 3.4653e-01, -3.6413e-01, 1.4748e-01),
    10: (-4.249, -7.037e-02, -1.6049e-01, 3.365e-01, -2.9795e-01, 1.3192e-01, -2.8639e-02, 2.4388e-03),
    11: (-1.6125, -4.2661e-01, 3.9905e-01, -2.4135e-01, 9.1766e-02, -2.1875e-02, 2.9866e-03, -1.762e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9128266B2/embodiment-8")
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
