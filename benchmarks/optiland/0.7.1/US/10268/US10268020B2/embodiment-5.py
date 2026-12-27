"""US10268020B2/embodiment-5: camera lens, 5 elements, 3.17 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.17 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.46307652, 5.276, (1.618, 49.82)),  # 1
    (8.949930796, 4.791, None),
    (-22.26467862, 1.929, (1.565, 54.5)),
    (5.000532284, 1.974, None),
    (16.61487319, 18.633, (2.003, 19.32)),  # 5
    (16.65021415, 0.415, None),
    (INF, -0.365, None),  # 7: stop
    (7.33612703, 5.57, (1.565, 58)),
    (-16.77952471, 0.05, None),
    (25.60485604, 3.58, (1.497, 81.61)),  # 10
    (-7.13360023, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 8.293, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.412702, -1.310044e-05, -1.743499e-07, 3.041586e-08, -3.048822e-10),
    4: (-0.6312456, -2.630883e-04, -1.406703e-05, 6.508433e-07, -9.544976e-09),
    8: (-6.591778, 1.398254e-03, -6.023888e-05, 1.549019e-06, -5.230985e-09),
    9: (3.877982, 9.226124e-04, 1.819351e-05, 1.157972e-07, -6.752057e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10268020B2/embodiment-5")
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
