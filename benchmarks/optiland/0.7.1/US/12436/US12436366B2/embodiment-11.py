"""US12436366B2/embodiment-11: camera lens, 5 elements, 14.88 mm, f/3.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 14.88 / 3.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.9, None),  # 1: stop
    (3.3554, 1.568, (1.545, 56.1)),
    (99.9989, 0.045, None),
    (9.0592, 0.476, (1.639, 23.5)),
    (3.4396, 0.294, None),  # 5
    (3.4254, 0.558, (1.587, 28.3)),
    (2.5847, 0.56, None),
    (INF, 1.511, None),
    (INF, -0.27, None),
    (5.0942, 0.486, (1.669, 19.5)),  # 10
    (7.7311, 0.774, None),
    (-20.0938, 0.416, (1.544, 56)),
    (-112.5868, -0.178, None),
    (INF, 2.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 5.048, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.4954, -1.2667838e-03, -3.6309049e-04, 5.1369488e-05, -1.3022868e-05, 3.4249123e-06, -1.19369e-06, 2.1893963e-07, -1.7472975e-08),
    3: (50.0, -7.1084548e-03, 1.0079891e-02, -7.5482877e-03, 3.9554757e-03, -1.3069716e-03, 2.5888116e-04, -2.813772e-05, 1.2919757e-06),
    4: (0.0, -2.5392612e-02, 2.6799543e-02, -1.9650368e-02, 9.7114201e-03, -3.1295599e-03, 6.2163047e-04, -6.8503637e-05, 3.2002444e-06),
    5: (-0.978606, -4.9448825e-02, 5.4987774e-02, -3.9244931e-02, 1.9584644e-02, -6.6458716e-03, 1.3883493e-03, -1.5101794e-04, 6.0123081e-06),
    6: (-5.09403, -5.5229964e-02, 5.1550634e-02, -2.8521206e-02, 1.2020055e-02, -3.6813239e-03, 6.8627738e-04, -5.5607254e-05, 0.0),
    7: (-5.55448, -1.2640661e-02, 2.0813983e-02, -1.1027236e-02, 5.2750438e-03, -1.9674115e-03, 4.5892276e-04, -4.7882473e-05, 0.0),
    10: (-21.3505, 8.6704876e-03, -3.8203589e-03, 2.7718981e-03, -7.1560313e-04, 1.4056691e-04, -1.9832966e-05, 1.0423942e-06, 0.0),
    11: (-42.5507, 1.0513213e-03, -2.5504605e-04, 1.0809568e-03, 1.3174088e-04, -1.3008638e-04, 3.3336428e-05, -3.9448102e-06, 0.0),
    12: (0.0, -2.2128217e-02, -2.1683081e-04, 6.8593793e-04, -2.7760005e-04, 8.5947605e-05, -2.5632333e-05, 2.1912323e-06, 0.0),
    13: (-74.693, -1.7625442e-02, -3.8056726e-04, 8.0799828e-04, -4.1169722e-04, 1.1295712e-04, -2.0985969e-05, 1.6469828e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436366B2/embodiment-11")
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
