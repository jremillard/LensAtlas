"""US9961244B2/embodiment-5: camera lens, 7 elements, 7.79 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.79 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.8, (1.709, 38.7)),  # 1
    (7.956, 2.107, None),
    (15.311, 2.067, (1.804, 46.6)),
    (-36.177, 0.88, None),
    (INF, -0.78, None),  # 5: stop
    (6.059, 2.35, (1.785, 48.3)),
    (-101.67, 1.245, None),
    (-13.5, 0.8, (1.761, 26.8)),
    (5.008, 1.148, None),
    (5.707, 3.408, (1.729, 54.7)),  # 10
    (-8.095, 0.1, None),
    (-15.705, 0.8, (1.639, 23.5)),
    (20.122, 0.675, None),
    (3.524, 0.8, (1.639, 23.5)),
    (3.397, 1.0, None),  # 15
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.847, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (21.516, 2.5315e-03, -6.6091e-04, 6.7945e-05, -3.3848e-06, -1.442e-07, 1.8645e-08),
    13: (35.872, -2.3104e-03, 4.937e-04, -1.0403e-04, 1.1268e-05, -7.3728e-07, 6.9715e-20),
    14: (-4.8895, -1.1743e-02, -1.8341e-04, 1.0484e-05, -8.8605e-07, 4.0054e-15, 4.6237e-17),
    15: (-1.046134, -2.2728e-02, 4.5498e-04, -2.2112e-05, 4.2558e-07, -1.7198e-17, -1.7669e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9961244B2/embodiment-5")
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
