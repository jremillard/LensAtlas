"""US9557534B1/embodiment-6: wide-angle lens, 6 elements, 3.88 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.88 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.769, 0.617, (1.544, 55.9)),  # 1
    (1.932, 1.489, None),
    (-7.996, 1.455, (1.544, 55.9)),
    (-4.198, 0.202, None),
    (INF, -0.152, None),  # 5: stop
    (3.317, 1.627, (1.544, 55.9)),
    (-2.174, 0.052, None),
    (-22.033, 0.53, (1.639, 23.5)),
    (2.517, 0.386, None),
    (-32.599, 0.863, (1.544, 55.9)),  # 10
    (-3.007, 1.449, None),
    (-3.43, 0.518, (1.544, 55.9)),
    (10.85, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.365, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.72513, -1.9725e-04, -2.8208e-03, 3.4282e-04, -1.5633e-05, 2.4007e-07, 0.0, 0.0),
    2: (-0.73563, 1.5388e-02, -4.5116e-03, 4.7475e-04, 1.5726e-04, -7.4757e-05, 0.0, 0.0),
    3: (-74.048, -2.1351e-02, 4.9717e-03, -2.7466e-03, 4.3372e-04, 1.424e-06, 0.0, 0.0),
    4: (-4.2933, -1.3148e-02, -4.0428e-04, 8.3617e-04, -6.6283e-05, 3.8437e-05, 0.0, 0.0),
    6: (1.1483, -1.0222e-02, -1.0645e-03, -4.2807e-03, 3.2199e-03, -1.2692e-03, 0.0, 0.0),
    7: (-0.48697, 4.4298e-02, -4.3986e-02, 2.4696e-02, -8.874e-03, 1.3268e-03, 0.0, 0.0),
    8: (-71.058, -4.3706e-02, 1.2156e-02, -1.5556e-02, 1.232e-02, -4.8132e-03, 7.9096e-04, 0.0),
    9: (-11.766, 5.2636e-03, 4.6728e-03, -5.1849e-03, 2.9221e-03, -7.9705e-04, 9.0021e-05, 0.0),
    10: (54.872, 1.0499e-03, 8.68e-03, -1.6016e-03, -3.7647e-04, 2.2291e-04, -3.3617e-05, 0.0),
    11: (-0.45211, 9.8766e-03, 2.5355e-03, 6.8743e-04, -1.3659e-04, 5.0595e-05, -1.0122e-05, 0.0),
    12: (-0.05425, -1.4542e-03, 1.0034e-03, 6.8754e-04, -2.3659e-04, 3.406e-05, -2.3078e-06, 6.0881e-08),
    13: (-57.462, -5.7387e-03, -1.4821e-03, 5.8416e-04, -1.0936e-04, 1.1129e-05, -6.1745e-07, 1.4818e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557534B1/embodiment-6")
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
