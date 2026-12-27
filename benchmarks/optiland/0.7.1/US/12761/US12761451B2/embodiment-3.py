"""US12761451B2/embodiment-3: wide-angle lens, 6 elements, 2.18 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.18 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.6778, 0.379, (1.544, 56)),  # 1
    (0.8382, 0.728, None),
    (INF, -0.197, None),
    (2.6187, 0.534, (1.669, 19.5)),
    (7.5327, 0.202, None),  # 5
    (INF, 0.039, None),  # 6: stop
    (10.0491, 1.109, (1.544, 56)),
    (-200.0, 0.069, None),
    (INF, -0.018, None),
    (2.0806, 0.83, (1.544, 56)),  # 10
    (-2.3691, 0.098, None),
    (-0.883, 0.502, (1.669, 19.5)),
    (-2.1697, 0.03, None),
    (1.3487, 1.5, (1.544, 56)),
    (5.896, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.9026, -5.1274957e-02, 1.9958958e-02, -2.9935464e-03, 2.3024239e-04, 0.0, 0.0, 0.0),
    2: (-0.832939, -9.7349459e-02, -3.5309553e-02, 2.4032659e-02, -2.6983467e-02, 2.7530998e-02, 0.0, 0.0),
    4: (0.974786, 5.9962397e-02, 1.0592574e-01, -3.1824286e-01, 4.0885747e-01, -2.073418e-01, 0.0, 0.0),
    5: (-88.0635, 2.8027673e-01, 4.6642227e-02, -3.7218232e-01, 1.8305993e+00, -2.3359609e+00, 0.0, 0.0),
    7: (-1.99915, 2.0956831e-01, -6.1220354e-01, 3.9197605e+00, -1.2548909e+01, 1.9292767e+01, -1.1491233e+01, 0.0),
    8: (0.0, -7.1597473e-01, 1.9264827e+00, -2.6556586e+00, 1.8892126e+00, -5.5421297e-01, 1.3231917e-02, 0.0),
    10: (-24.1048, -4.9717121e-01, 1.2598166e+00, -1.5305818e+00, 1.0221253e+00, -3.560995e-01, 5.450151e-02, 0.0),
    11: (-6.67945, -9.6092533e-02, 2.3976598e-01, -1.2509647e+00, 2.3391989e+00, -2.1704308e+00, 1.0014379e+00, -1.7840046e-01),
    12: (-0.836173, 8.8137595e-01, -1.1084022e+00, 4.9246795e-01, 6.397465e-01, -1.1610704e+00, 7.06168e-01, -1.5386583e-01),
    13: (0.228864, 2.7733832e-01, -2.0586172e-01, 7.6096797e-02, 1.135547e-02, -2.735762e-02, 1.3156901e-02, -2.2267553e-03),
    14: (-1.01071, -2.4812326e-01, 1.9751975e-01, -1.6113034e-01, 8.8881028e-02, -3.0570443e-02, 5.976353e-03, -5.023657e-04),
    15: (-90.0, 3.3721108e-02, -1.9273018e-02, 2.6545705e-03, 6.6123604e-04, -3.2749537e-04, 4.9393526e-05, -2.6836821e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12761451B2/embodiment-3")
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
