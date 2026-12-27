"""US8743480B2/embodiment-4: wide-angle lens, 5 elements, 2.18 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.18 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.945, 0.668, (1.535, 56.3)),  # 1
    (-2.203, 0.334, None),
    (-3.476, 0.452, (1.535, 56.3)),
    (-3.394, -0.03, None),
    (INF, 0.134, None),  # 5: stop
    (-25.435, 1.029, (1.542, 62.9)),
    (-0.945, 0.473, None),
    (-0.479, 0.354, (1.64, 23.3)),
    (-1.29, 0.125, None),
    (0.807, 0.765, (1.544, 55.9)),  # 10
    (1.758, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.355, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-19.346, 2.06e-02, -3.2645e-03, -2.4002e-05, 2.2012e-04, -3.7549e-05, 2.3479e-06, 0.0),
    2: (-17.959, 3.1681e-02, -1.7428e-02, 1.0946e-02, -4.7926e-03, 1.3734e-03, -1.5814e-04, 0.0),
    3: (-8.2402, 8.9406e-02, -5.0114e-01, 9.3591e-01, -2.7594e-01, -1.7836e+00, 1.8773e+00, 0.0),
    4: (-14.997, -1.9049e-01, 9.7634e-02, -9.7587e-01, 3.0646e+00, 2.2421e-01, -3.1281e-08, 0.0),
    6: (-20.0, -3.2539e-01, 3.6611e-01, -3.7937e+00, 7.5413e+00, 9.1497e+00, -2.4867e+01, 0.0),
    7: (-5.3181, -6.6446e-01, 8.2444e-01, -9.6831e-01, 5.9231e-01, -2.8682e-01, -1.5308e-01, 0.0),
    8: (-2.9058, -5.9685e-01, 1.7556e+00, -2.1898e+00, 1.4623e+00, -4.4871e-01, 2.325e-02, 1.4517e-05),
    9: (-0.68022, -1.5012e-01, 6.7091e-01, -6.1093e-01, 3.1131e-01, -8.8501e-02, 1.0428e-02, 9.9903e-06),
    10: (-5.9278, -1.4092e-02, -4.3548e-02, 3.0215e-02, -1.2058e-02, 2.8174e-03, -3.2891e-04, 0.0),
    11: (-0.48272, -7.636e-02, -2.4091e-02, 2.3179e-02, -9.1572e-03, 1.9273e-03, -2.1646e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743480B2/embodiment-4")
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
