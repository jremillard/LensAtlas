"""US10429617B2/embodiment-5: miniature camera lens, 7 elements, 1.946 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.946 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.11669021, 10.52, (1.544, 55.96)),  # 1
    (2.996782255, 22.036, None),
    (-27.470082, 15.46, (1.643, 22.47)),
    (-13.55356119, 4.439, None),
    (INF, 0.201, None),  # 5: stop
    (9.700890815, 2.939, (1.535, 56.27)),
    (-6.272801427, 0.571, None),
    (-8.328325349, 0.754, (1.643, 22.47)),
    (8.301904277, 0.282, None),
    (14.35062563, 2.617, (1.544, 55.96)),  # 10
    (-5.325968663, 0.209, None),
    (-93.13918811, 2.407, (1.544, 55.96)),
    (-5.337686817, 0.212, None),
    (-6.715889361, 0.674, (1.643, 22.47)),
    (123.3131021, 1.69, None),  # 15
    (INF, 1.4, (1.517, 64.2)),
    (INF, 0.653, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.97943, 4.039217e-06, -7.581391e-09, 3.767506e-12, -5.381842e-16, 0.0, 0.0),
    2: (-0.9039588, -8.423909e-04, 1.906965e-05, -2.540042e-07, 1.240046e-09, -1.022898e-15, -4.220392e-25),
    3: (0.0, -3.251898e-05, 6.980441e-08, 8.673362e-10, 4.653024e-12, -5.162291e-14, -5.198991e-23),
    4: (-1.255837, 1.802094e-04, -1.849792e-06, 1.922355e-08, -6.989719e-11, 1.040584e-13, -4.519855e-25),
    6: (0.0, -1.512598e-04, -1.583704e-04, 8.660024e-06, -2.180796e-06, -1.922407e-18, -3.749962e-25),
    7: (0.0, 1.542011e-04, -3.789516e-04, 2.188677e-05, -1.073298e-06, -4.541726e-18, -3.748273e-25),
    8: (0.0, -3.222794e-03, -2.007473e-04, 2.810565e-05, -3.598468e-07, 4.492257e-19, -3.750441e-25),
    9: (0.0, -3.237022e-03, 1.257302e-04, -4.01111e-06, -9.718075e-08, 2.519247e-18, -3.747147e-25),
    10: (0.0, -3.860107e-04, -8.683372e-06, 9.981464e-07, -9.176555e-08, -1.526479e-18, -3.750304e-25),
    11: (0.0, 1.568167e-03, 6.40039e-06, 2.63664e-06, 1.648502e-07, -2.749622e-17, -3.750941e-25),
    12: (0.0, -1.527398e-04, -1.288686e-04, 5.310242e-06, -7.00104e-08, 2.52213e-17, -3.749005e-25),
    13: (0.0, 1.511842e-03, 2.639496e-06, -1.236299e-07, 7.598682e-08, -2.851015e-17, -3.754816e-25),
    14: (0.0, 1.510367e-03, 4.840919e-05, -6.096971e-07, -1.457904e-08, 1.080894e-17, -3.730912e-25),
    15: (0.0, -1.342388e-04, 2.045603e-06, -1.180844e-07, -7.765985e-09, 8.534476e-18, -3.792771e-25),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429617B2/embodiment-5")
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
