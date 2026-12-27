"""US9316811B2/embodiment-5: miniature camera lens, 6 elements, 5.16 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.16 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.27, None),  # 1: stop
    (1.843, 0.654, (1.544, 55.9)),
    (21.938, 0.067, None),
    (-6.244, 0.264, (1.634, 23.8)),
    (-6.322, 0.333, None),  # 5
    (-6.47, 0.417, (1.544, 55.9)),
    (-5.369, 0.337, None),
    (-2.705, 0.793, (1.634, 23.8)),
    (-3.28, 0.086, None),
    (-23.915, 1.237, (1.634, 23.8)),  # 10
    (4.344, 0.291, None),
    (2.535, 0.652, (1.562, 40.5)),
    (2.172, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.435, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.056633, -6.4074e-03, -1.6631e-02, 3.6746e-02, -7.9371e-02, 6.5299e-02, -2.8101e-02, 1.1684e-03),
    3: (-90.0, -9.5242e-02, 1.2349e-01, -1.7981e-01, 1.8557e-01, -1.3434e-01, 3.8545e-02, -1.3625e-03),
    4: (-90.0, -1.2723e-01, 3.586e-01, -5.4375e-01, 5.6825e-01, -3.2931e-01, 8.1796e-02, -3.5588e-03),
    5: (-1.5445, 2.5039e-02, 4.6232e-02, 5.7505e-02, -2.0649e-01, 2.3227e-01, -8.7346e-02, 2.7859e-03),
    6: (-90.0, -3.5096e-02, -4.6862e-02, 1.5646e-01, -2.5149e-01, 2.0402e-01, -5.2034e-02, -8.5479e-04),
    7: (1.6217, -1.8745e-02, -5.3864e-04, 1.1584e-02, -1.8696e-01, 3.0035e-01, -1.9805e-01, 5.173e-02),
    8: (0.99949, -2.4891e-03, -1.0674e-02, -9.2395e-03, -9.0033e-02, 9.8748e-02, -4.7253e-02, 7.2978e-03),
    9: (-8.7407, -4.0337e-02, 4.7067e-02, -1.0749e-02, -4.8186e-02, 4.4229e-02, -1.5531e-02, 2.1e-03),
    10: (-32.76, -5.7833e-02, 4.1441e-02, -5.4706e-03, -3.8212e-02, 3.0971e-02, -1.0092e-02, 1.2555e-03),
    11: (-37.907, -5.4865e-02, 4.1395e-02, -1.9523e-02, 5.1597e-03, -7.6704e-04, 6.0633e-05, -1.9989e-06),
    12: (-4.3775, -1.4697e-01, 6.601e-02, -1.9885e-02, 3.888e-03, -4.5536e-04, 2.8983e-05, -7.7291e-07),
    13: (-1.1869, -1.0803e-01, 3.5469e-02, -9.6268e-03, 1.8034e-03, -2.0793e-04, 1.2964e-05, -3.2981e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316811B2/embodiment-5")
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
