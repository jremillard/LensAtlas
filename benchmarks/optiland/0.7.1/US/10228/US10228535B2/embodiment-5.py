"""US10228535B2/embodiment-5: wide-angle lens, 6 elements, 1.8 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.8 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.451, 1.339, (1.816, 23.8)),  # 1
    (2.754, 2.083, None),
    (-3.175, 0.8, (1.535, 56)),
    (18.946, 0.431, None),
    (7.386, 0.939, (1.634, 20.4)),  # 5
    (-56.987, 0.159, None),
    (-23.73, 3.693, (1.816, 23.8)),
    (-3.498, 0.509, None),
    (INF, 0.869, None),  # 9: stop
    (5.703, 2.568, (1.787, 46.5)),  # 10
    (-4.833, 0.209, None),
    (-3.157, 0.6, (1.816, 23.8)),
    (-6.844, 0.5, None),
    (INF, 0.4, (1.508, 64.2)),
    (INF, 0.901, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, 4.0626e-02, -3.7954e-03, 2.5743e-04, 1.4405e-06, 9.8499e-15, 1.0566e-16, 3.4398e-19),
    4: (0.0, -1.334e-02, 1.8553e-02, -5.2398e-03, 4.0055e-04, -7.7699e-16, -1.515e-18, -4.8026e-19),
    5: (-3.6345, -5.7267e-02, 2.3052e-02, -6.6822e-03, 6.6546e-04, 6.0021e-18, -3.4796e-21, 1.1752e-22),
    6: (-30.0, -7.9164e-03, 1.0448e-02, -2.9067e-03, 6.1688e-04, 2.099e-18, 1.9213e-20, 2.7824e-22),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228535B2/embodiment-5")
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
