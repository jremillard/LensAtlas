"""US10429617B2/embodiment-2: miniature camera lens, 7 elements, 3.671 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.671 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (81.94537725, 4.0, (1.544, 55.96)),  # 1
    (22.66583932, 19.463, None),
    (114.9776532, 3.408, (1.544, 55.96)),
    (9.808412784, 11.083, None),
    (-22.23957933, 18.543, (1.661, 20.4)),  # 5
    (-16.49527087, 10.985, None),
    (INF, 0.2, None),  # 7: stop
    (9.376861898, 3.18, (1.544, 55.96)),
    (-16.23510379, 0.206, None),
    (-114.5421146, 0.791, (1.661, 20.4)),  # 10
    (9.563609462, 2.887, None),
    (9.045898987, 6.662, (1.544, 55.96)),
    (-9.691306405, 0.054, None),
    (-11.87553042, 6.431, (1.661, 20.4)),
    (34.44110767, 0.371, None),  # 15
    (INF, 1.0, (1.517, 64.2)),
    (INF, 1.003, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.9975224, -2.387843e-07, -9.00776e-11),
    2: (0.0, 1.274951e-05, 1.049945e-14),
    3: (0.0, 1.556386e-05, -2.483334e-08),
    4: (0.0, -4.325904e-05, 5.353425e-07),
    5: (0.0, -4.892141e-05, 8.138875e-09),
    6: (-0.4664872, 2.087611e-05, 1.714768e-08),
    8: (-0.7838298, -4.859413e-06, -9.118292e-07),
    9: (0.0, 3.566666e-04, -2.404659e-06),
    10: (0.0, 3.477982e-04, -9.151681e-07),
    11: (0.0, 4.569773e-05, -6.601746e-07),
    12: (0.0, -1.495308e-04, -6.431152e-07),
    13: (0.0, 1.674443e-04, 3.427121e-06),
    14: (0.0, -1.968512e-04, 3.082871e-06),
    15: (0.0, -3.70816e-04, 1.086579e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429617B2/embodiment-2")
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
