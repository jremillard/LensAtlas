"""US11480757B2/embodiment-5: telephoto lens, 3 elements, 27.75 mm, f/3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 27.75 / 3.34

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.46, 1.561, (1.639, 23.5)),  # 1
    (18.943, 0.04, None),
    (10.94, 1.085, (1.66, 20.4)),
    (3.873, 1.256, None),
    (20.492, 1.226, (1.804, 46.6)),  # 5
    (-33.022, -0.188, None),
    (INF, 5.188, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.647, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.71817, -1.7898e-03, 8.4072e-05, -3.6247e-07, 4.2804e-07, -1.0923e-07, 7.2455e-09, -1.5904e-10),
    2: (0.0, -7.0552e-03, 1.3391e-03, -1.0644e-04, 2.6781e-09, 5.1861e-07, -2.9438e-08, 5.1201e-10),
    3: (0.0, -4.1561e-03, 5.9099e-04, -1.1956e-05, -9.1976e-06, 1.1935e-06, -5.8466e-08, 1.0318e-09),
    4: (0.0, -1.2114e-03, -7.7809e-04, 7.2575e-05, -7.035e-07, -6.3639e-07, 5.8423e-08, -1.8309e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-5")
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
