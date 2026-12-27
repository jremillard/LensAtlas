"""US12422650B2/embodiment-2: miniature camera lens, 5 elements, 2.32 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.32 / 2.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.8039, 0.991, (1.66, 20.4)),  # 1
    (2.3898, 0.33, None),
    (INF, 0.01, None),  # 3: stop
    (INF, 2.0, (1.945, 17.9)),
    (INF, 0.1, None),  # 5
    (INF, 0.03, None),
    (1.9492, 0.769, (1.544, 56)),
    (-2.9505, -0.305, None),
    (INF, 0.494, None),
    (8.3949, 1.6, (1.686, 18.4)),  # 10
    (2.697, 0.27, None),
    (-9.0129, 0.547, (1.544, 56)),
    (-5.7743, 0.177, None),
    (1.753, 0.32, (1.686, 18.4)),
    (5.2569, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (21.2086, -1.0192138e-01, 3.6402271e-01, -1.5748152e+00, 3.9164661e+00, -5.7548121e+00, 4.7631825e+00, -1.9399317e+00, 2.5479145e-01, 0.0, 0.0),
    2: (-53.5224, 2.7997745e-01, 1.5309626e-01, -1.3503865e+01, 9.6509359e+01, -3.4422468e+02, 6.4294542e+02, -5.3737869e+02, 9.2728193e+01, 0.0, 0.0),
    7: (-1.72435, -1.4769582e-01, 7.0686388e-01, -2.3619497e+00, 4.6740386e+00, -5.8862277e+00, 4.7718549e+00, -2.4575727e+00, 7.5456326e-01, -1.0872166e-01, 0.0),
    8: (3.0908, -2.3797074e-01, 1.1132251e+00, -2.8783062e+00, 4.2366057e+00, -3.702956e+00, 1.9504175e+00, -6.3005004e-01, 1.3686488e-01, -1.9554558e-02, 0.0),
    10: (38.7177, -1.6073625e-01, 4.6031623e-01, -7.4751648e-01, -3.8188427e-01, 3.2949583e+00, -5.4349415e+00, 4.6786278e+00, -2.3177718e+00, 6.2761903e-01, -7.2307086e-02),
    11: (-90.0, 3.2105564e-01, -1.4026242e+00, 5.3143496e+00, -1.4421043e+01, 2.4998723e+01, -2.7950867e+01, 2.0233466e+01, -9.1480135e+00, 2.3405629e+00, -2.5815462e-01),
    12: (-90.0, -1.6030761e-01, 2.8761728e-01, 1.8550064e+00, -9.2907003e+00, 1.8892058e+01, -2.202937e+01, 1.6012744e+01, -7.2160663e+00, 1.8505801e+00, -2.0658342e-01),
    13: (16.5072, 4.5477252e-01, -5.996343e+00, 2.293961e+01, -5.1479805e+01, 7.5545067e+01, -7.3778746e+01, 4.7467665e+01, -1.9358893e+01, 4.5470676e+00, -4.6944548e-01),
    14: (-2.63956, 1.3375718e+00, -8.1312898e+00, 2.5531325e+01, -7.2619666e+01, 1.5751597e+02, -2.2464928e+02, 2.0224498e+02, -1.1095141e+02, 3.388761e+01, -4.4145681e+00),
    15: (-0.351923, 1.6357659e+00, -6.9738418e+00, 1.3364951e+01, -1.6669319e+01, 1.6051856e+01, -1.202379e+01, 6.3790391e+00, -2.1454497e+00, 3.979364e-01, -3.0015317e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-2")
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
