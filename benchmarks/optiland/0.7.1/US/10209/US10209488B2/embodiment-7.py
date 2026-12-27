"""US10209488B2/embodiment-7: wide-angle lens, 5 elements, 1.59 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.59 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.642, 0.37, (1.545, 56.1)),  # 1
    (-281.253, 0.505, None),
    (INF, 0.03, None),  # 3: stop
    (5.775, 0.785, (1.545, 56.1)),
    (-1.058, -0.127, None),  # 5
    (INF, 0.157, None),
    (2.33, 0.22, (1.66, 20.4)),
    (1.365, 0.255, None),
    (-4.55, 0.808, (1.545, 56.1)),
    (-0.785, 0.038, None),  # 10
    (0.962, 0.3, (1.66, 20.4)),
    (0.498, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-51.651, 2.8843e-01, -2.0867e-01, 1.1314e-01, -1.0828e-02, -1.3513e-02, 3.8124e-03, 0.0),
    2: (-90.0, 8.3652e-01, -1.1983e+00, 2.3176e+00, -2.9081e+00, 3.588e+00, -1.9987e+00, 0.0),
    4: (-12.861, -9.6076e-02, -7.0407e-01, 6.8855e+00, -5.7383e+01, 1.5954e+02, 0.0, 0.0),
    5: (-0.06351, -4.3514e-01, 1.872e+00, -3.8318e+00, 8.8638e-01, 1.9816e+00, 0.0, 0.0),
    7: (-46.374, -4.2809e-01, 6.6269e-01, 3.5256e-01, -2.8454e+00, 2.6384e+00, -4.7533e-01, 0.0),
    8: (-1.902, -3.6688e-01, 2.4695e-02, 1.3952e+00, -2.6981e+00, 2.0608e+00, -5.7203e-01, 0.0),
    9: (0.99168, 4.3948e-01, -4.87e-01, -4.3163e-01, 1.8722e+00, -2.1664e+00, 1.1322e+00, -2.2794e-01),
    10: (-4.7713, -1.4812e-01, 4.6497e-01, -7.6835e-01, 6.7954e-01, -3.1902e-01, 8.037e-02, -9.4343e-03),
    11: (-4.8346, -2.0975e-01, -1.0201e-01, 2.2687e-01, -3.0376e-01, 2.2089e-01, -7.3003e-02, 8.8321e-03),
    12: (-3.2683, -2.2278e-01, 1.2159e-01, -5.3872e-02, 1.666e-02, -3.7742e-03, 6.2618e-04, -5.2292e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209488B2/embodiment-7")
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
