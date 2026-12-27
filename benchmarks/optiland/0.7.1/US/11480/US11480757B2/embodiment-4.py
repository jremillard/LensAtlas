"""US11480757B2/embodiment-4: telephoto lens, 3 elements, 27.76 mm, f/3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 27.76 / 3.34

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.362, 1.591, (1.566, 37.4)),  # 1
    (-22.269, 0.04, None),
    (4.328, 1.001, (1.614, 26)),
    (2.345, 1.564, None),
    (-434.783, 1.063, (1.804, 46.6)),  # 5
    (-15.421, -0.411, None),
    (INF, 5.411, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.561, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.0017, 2.0339e-03, -1.2045e-04, -1.9495e-06, 1.724e-06, -1.7902e-07, 7.8405e-09, -1.2366e-10),
    2: (0.0, 6.1213e-03, -8.6629e-04, 8.7635e-05, -2.8844e-06, -2.3725e-07, 2.2096e-08, -4.9257e-10),
    3: (0.0, -1.1716e-02, 3.1492e-04, 1.2313e-05, 2.3541e-06, -7.185e-07, 4.987e-08, -1.1492e-09),
    4: (-1.0, -2.0518e-02, 2.4736e-03, -2.7246e-04, 2.7648e-05, -2.1828e-06, 1.0406e-07, -2.1139e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-4")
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
