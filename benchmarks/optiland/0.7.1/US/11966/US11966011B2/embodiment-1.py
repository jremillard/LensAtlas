"""US11966011B2/embodiment-1: wide-angle lens, 2 elements, 0.42 mm, f/2.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 20.0
STOP = 3
EPD = 0.42 / 2.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (-0.7596, 0.8956, (1.54, 56.1)),  # 1
    (-1.8631, 0.4342, None),
    (INF, -0.0085, None),  # 3: stop
    (0.5477, 0.2272, (1.64, 23.5)),
    (-0.965, 0.3651, None),  # 5
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.0682, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.5108, 7.4497e-01, -1.299e+00, 1.562e+00, -1.1998e+00, 5.4915e-01, -1.1617e-01, 0.0, 0.0, 0.0),
    2: (5.5467, 4.4004e+00, -3.2641e+00, 6.0072e+01, -1.0272e+03, 1.2218e+04, -2.0684e+04, 0.0, 0.0, 0.0),
    4: (-3.6869, 2.0273e+00, 2.9497e+02, -4.6285e+03, -1.8928e+05, -7.9391e+05, 9.6812e+06, -4.9938e+07, 0.0, 0.0),
    5: (-22.2296, 4.1399e+00, 6.7409e+01, -3.8585e+03, 1.2885e+05, -3.7817e+05, 8.4012e+06, -6.4516e+08, -1.9225e+10, -1.1208e+09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11966011B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
