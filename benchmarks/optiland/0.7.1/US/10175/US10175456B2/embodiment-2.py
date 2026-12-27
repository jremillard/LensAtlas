"""US10175456B2/embodiment-2: miniature camera lens, 6 elements, 4.63 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.63 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.309, None),  # 1: stop
    (1.514, 0.885, (1.545, 56.1)),
    (-15.408, 0.078, None),
    (-4.597, 0.21, (1.66, 20.4)),
    (-35.585, 0.106, None),  # 5
    (2.999, 0.25, (1.634, 23.8)),
    (1.752, 0.61, None),
    (6.948, 0.299, (1.66, 20.4)),
    (8.389, 0.315, None),
    (-19.488, 0.624, (1.545, 56.1)),  # 10
    (3.488, 0.05, None),
    (1.867, 0.7, (1.584, 28.2)),
    (2.537, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.385, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.97084, 2.7857e-02, 1.0022e-02, -2.3325e-02, 2.424e-02, -1.724e-02, 0.0, 0.0),
    3: (90.0, 7.7381e-02, -1.9465e-01, 2.4808e-01, -2.1212e-01, 6.7517e-02, 0.0, 0.0),
    4: (2.4035, 2.7629e-01, -4.1026e-01, 6.8557e-01, -5.7092e-01, 1.8481e-01, 0.0, 0.0),
    5: (90.0, 1.8787e-01, -1.2745e-01, 3.967e-01, -2.4125e-01, 1.0748e-01, 0.0, 0.0),
    6: (-28.279, -6.515e-02, 1.0187e-01, -3.6501e-02, 8.5724e-02, -5.1267e-02, 0.0, 0.0),
    7: (-4.9938, -4.8168e-02, 1.8532e-01, -2.0442e-01, 1.8812e-01, -8.4147e-02, 0.0, 0.0),
    8: (23.921, -7.8513e-02, 1.7737e-03, 2.4494e-02, -3.7956e-02, 1.9013e-02, -3.7666e-03, 0.0),
    9: (29.845, -7.1464e-02, -4.9766e-02, 9.1127e-02, -7.3889e-02, 2.9946e-02, -4.6073e-03, 0.0),
    10: (-90.0, 3.9031e-02, -1.9541e-01, 1.7506e-01, -9.9087e-02, 3.2607e-02, -4.2406e-03, 0.0),
    11: (2.1188, -1.112e-01, 1.0735e-02, 1.9644e-02, -1.7957e-02, 5.1302e-03, -5.1213e-04, 0.0),
    12: (-8.0998, -1.0866e-01, 1.0862e-02, 3.8472e-02, -2.9058e-02, 8.555e-03, -1.1358e-03, 5.678e-05),
    13: (-0.16175, -1.3182e-01, 3.0986e-02, -2.1782e-03, -1.6731e-03, 5.4723e-04, -7.2539e-05, 3.8321e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175456B2/embodiment-2")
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
