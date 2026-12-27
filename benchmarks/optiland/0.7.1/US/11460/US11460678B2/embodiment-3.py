"""US11460678B2/embodiment-3: wide-angle lens, 7 elements, 1.46 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.46 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.663, 0.834, (1.544, 56)),  # 1
    (1.868, 1.046, None),
    (4.942, 0.47, (1.607, 26.6)),
    (4.086, 0.351, None),
    (INF, -0.062, None),  # 5: stop
    (4.485, 0.467, (1.583, 30.2)),
    (-5.919, 0.067, None),
    (INF, 0.041, None),
    (3.794, 0.823, (1.544, 56)),
    (-3.139, 0.198, None),  # 10
    (-27.903, 0.25, (1.698, 16.3)),
    (3.605, 0.052, None),
    (1.877, 1.096, (1.544, 56)),
    (-3.522, 0.487, None),
    (10.727, 0.58, (1.705, 14)),  # 15
    (2.759, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.286, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-90.0, 4.0512e-02, -1.1037e-02, 2.1428e-03, -2.7326e-04, 2.212e-05, -1.0301e-06, 2.1154e-08, 0.0, 0.0),
    2: (-3.1518, 2.3042e-01, -1.8289e-01, 2.7179e-01, -2.8776e-01, 1.7865e-01, -5.8059e-02, 7.4645e-03, 0.0, 0.0),
    3: (0.0, -4.3496e-02, -1.8856e-02, 8.9692e-02, -1.4958e-01, 1.5858e-01, -1.1848e-01, 5.9343e-02, -1.747e-02, 2.2631e-03),
    4: (2.0019, 6.8206e-02, -1.1197e-01, 1.5562e+00, -7.3628e+00, 2.2219e+01, -4.2149e+01, 4.859e+01, -3.1192e+01, 8.5283e+00),
    6: (0.0, 3.3946e-02, 4.9048e-01, -4.7548e+00, 3.0255e+01, -1.2032e+02, 3.0143e+02, -4.6377e+02, 4.0081e+02, -1.4932e+02),
    7: (0.0, 4.1064e-02, -5.1376e-02, -5.6473e-02, 3.2567e+00, -2.0033e+01, 6.0917e+01, -1.0172e+02, 8.9316e+01, -3.2389e+01),
    9: (0.0, 4.0308e-02, 8.4809e-02, -6.2005e-01, 2.0983e+00, -4.3226e+00, 5.562e+00, -4.3371e+00, 1.8781e+00, -3.4724e-01),
    10: (-24.122, -1.1901e-01, -6.4369e-01, 2.5347e+00, -6.4098e+00, 1.0636e+01, -1.1146e+01, 7.0896e+00, -2.4758e+00, 3.604e-01),
    11: (-90.0, 6.7942e-02, -1.1016e+00, 2.4113e+00, -3.2038e+00, 8.8086e-01, 3.163e+00, -4.1245e+00, 2.0717e+00, -3.9714e-01),
    12: (-1.0, -4.0297e-02, -1.0618e+00, 3.4901e+00, -6.0458e+00, 6.3925e+00, -4.246e+00, 1.7382e+00, -4.0156e-01, 3.9983e-02),
    13: (-9.4548, -1.149e-01, -4.714e-01, 1.5538e+00, -2.1118e+00, 1.62e+00, -7.4201e-01, 1.9571e-01, -2.5956e-02, 1.1594e-03),
    14: (0.0, -2.5694e-02, -1.392e-01, 1.0017e-01, -1.5355e-02, 4.7263e-02, -7.4979e-02, 4.3696e-02, -1.1555e-02, 1.1824e-03),
    15: (0.0, -1.2543e-01, 8.3976e-02, -7.8918e-01, 1.3874e+00, -1.1458e+00, 5.3379e-01, -1.4495e-01, 2.1495e-02, -1.3472e-03),
    16: (0.0, -2.673e-03, -2.2258e-01, 2.0236e-01, -9.2007e-02, 2.5017e-02, -4.2602e-03, 4.4715e-04, -2.6548e-05, 6.8407e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-3")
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
