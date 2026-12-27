"""US12306465B2/embodiment-2: miniature camera lens, 5 elements, 6.41 mm, f/1.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.41 / 1.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (9.4417, 2.251, (1.544, 56)),
    (-67.3738, 1.034, None),
    (-2.8426, 1.449, (1.686, 18.4)),
    (-4.12, 0.355, None),  # 5
    (3.8918, 2.9, (1.744, 44.8)),
    (-7.3899, 0.13, None),
    (-3.8342, 1.232, (1.66, 20.4)),
    (-4.8804, 0.305, None),
    (-2.9066, 0.5, (1.669, 19.5)),  # 10
    (-13.8845, 0.936, None),
    (INF, 1.553, (1.517, 64.2)),
    (INF, 0.279, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.269465, -2.60023e-03, -2.22426e-04, 1.41756e-05, -2.90722e-06, 0.0, 0.0),
    3: (-50.0, -4.85442e-03, -3.96751e-04, -1.97815e-05, 3.1264e-06, 0.0, 0.0),
    4: (-0.407134, 1.32763e-02, -1.8277e-03, 1.24765e-04, 8.9433e-08, 0.0, 0.0),
    5: (-3.23567, -1.18168e-03, -2.10877e-04, 2.15218e-05, -5.83658e-07, 0.0, 0.0),
    6: (-0.755472, -3.32218e-03, 1.00965e-04, -1.11426e-05, 2.67597e-07, 0.0, 0.0),
    7: (-4.27335, 1.25562e-03, -2.42892e-05, -6.75155e-06, 2.49787e-07, 0.0, 0.0),
    8: (-9.93159, 4.742e-03, -1.1076e-04, -1.36755e-05, -5.95415e-08, 3.89677e-08, 0.0),
    9: (-24.8707, 4.871e-03, -4.24343e-05, -1.8818e-05, -1.08326e-06, 1.04657e-07, 0.0),
    10: (-7.28358, 2.88877e-03, 3.99758e-04, -8.34473e-06, -1.44277e-06, -6.47163e-08, 5.0824e-09),
    11: (-50.0, 1.91976e-02, -1.54631e-03, 1.326e-04, 8.91826e-06, -2.31736e-06, 9.10358e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12306465B2/embodiment-2")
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
