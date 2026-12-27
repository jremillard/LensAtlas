"""US12782690B2/table-1: miniature camera lens, 7 elements, 1.453 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.453 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.322, None),  # 1: stop
    (8.4, 0.6, (1.8707, 40.73)),
    (2.713, 1.077, None),
    (0.972, 0.418, (1.5346, 55.69)),
    (0.637, 0.933, None),  # 5
    (4.26, 0.789, (1.6613, 20.37)),
    (7.897, 0.795, None),
    (-17.813, 1.631, (1.5928, 68.35)),
    (-2.0, 0.05, None),
    (3.901, 1.87, (1.5444, 55.82)),  # 10
    (-4.323, 0.03, None),
    (-4.976, 0.569, (1.661, 20.53)),
    (2.814, 0.313, None),
    (1.695, 1.337, (1.5444, 55.82)),
    (-18.197, 0.375, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    4: (-0.89513, -4.6639e-02, 9.0672e-03, -8.2764e-02, 7.0828e-02, -3.3328e-02, 1.1412e-02, -3.096e-03, 6.3966e-04, -9.1478e-05, 7.9268e-06, -2.9919e-07, -5.7482e-09, 6.2854e-10, 0.0),
    5: (-4.4076, 1.5031e+00, -4.5345e+00, 1.2392e+01, -2.7171e+01, 4.4493e+01, -5.3657e+01, 4.7652e+01, -3.1149e+01, 1.4888e+01, -5.116e+00, 1.2239e+00, -1.9207e-01, 1.7591e-02, -7.0092e-04),
    6: (5.0035, 3.1459e-02, 3.096e-01, -1.7884e+00, 7.1285e+00, -1.9368e+01, 3.7201e+01, -5.1528e+01, 5.1914e+01, -3.7998e+01, 1.996e+01, -7.3191e+00, 1.776e+00, -2.5587e-01, 1.6545e-02),
    7: (41.729, 8.638e-02, -9.5851e-02, 5.3221e-01, -7.9765e-01, -2.0363e+00, 1.2643e+01, -2.8318e+01, 3.5382e+01, -2.5905e+01, 1.0404e+01, -1.7719e+00, 0.0, 0.0, 0.0),
    10: (-2.8324, 5.8153e-03, -5.1035e-03, 4.4242e-03, -2.4718e-03, 7.798e-04, -9.1532e-05, -1.7268e-05, 6.059e-06, -4.8493e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-88.275, -1.8273e-01, 1.1683e-02, 1.2179e-01, -1.087e-01, 4.679e-02, -1.1543e-02, 1.6396e-03, -1.2204e-04, 3.5479e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-68.59, -2.046e-01, 6.3605e-02, 7.5844e-02, -8.5393e-02, 3.9655e-02, -1.0342e-02, 1.5659e-03, -1.2738e-04, 4.2486e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-26.82, -8.0257e-02, 9.3466e-02, -6.3761e-02, 3.0851e-02, -1.0354e-02, 2.2913e-03, -3.1575e-04, 2.4464e-05, -8.1247e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-6.5675, -3.7442e-03, 1.3246e-02, -1.001e-02, 4.1406e-03, -1.078e-03, 1.8744e-04, -2.1502e-05, 1.4509e-06, -4.2554e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-23.323, 3.0671e-02, -1.093e-02, 7.3475e-03, -4.7954e-03, 1.7247e-03, -3.4262e-04, 3.7944e-05, -2.1991e-06, 5.2035e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782690B2/table-1")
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
