"""US8089698B1/embodiment-7: wide-angle lens, 4 elements, 0.54 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.54 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.123, 2.451, (1.543, 56.5)),  # 1
    (0.6725, 1.911, None),
    (1.79688, 2.592, (1.634, 23.8)),
    (4.2191, 0.148, None),
    (25.0942, 0.686, (1.514, 56.8)),  # 5
    (-1.63153, 0.002, None),
    (INF, 0.202, None),  # 7: stop
    (3.6376, 0.653, (1.514, 56.8)),
    (-1.01683, 0.283, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.287, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.72962, -8.06756e-04, 8.30786e-06, 4.07527e-08, -1.02947e-09),
    2: (-0.921576, 6.67318e-03, -1.40909e-02, 1.73873e-03, -5.12654e-04),
    3: (-0.154291, 3.93636e-03, -1.09593e-03, 4.03086e-04, 0.0),
    4: (39.5465, 1.72763e-01, -2.19001e-01, 5.04804e-01, -7.83518e-05),
    5: (0.0, -1.45419e-01, -1.77245e-02, -2.2786e-01, 1.88804e+00),
    6: (0.950659, -2.29613e-01, 3.22294e-03, 6.20637e-01, -1.44056e-01),
    8: (0.0, -2.46907e-01, -6.57568e-02, -2.75238e-01, 0.0),
    9: (0.0, 1.77563e-01, -4.09523e-02, -1.07186e-01, -6.19004e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8089698B1/embodiment-7")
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
