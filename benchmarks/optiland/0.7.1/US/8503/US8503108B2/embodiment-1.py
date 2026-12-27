"""US8503108B2/embodiment-1: miniature camera lens, 4 elements, 4.52 mm, f/2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.52 / 2.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.67278, 0.682, (1.544, 55.9)),
    (-8.0593, 0.251, None),
    (-1.76465, 0.473, (1.634, 23.8)),
    (-3.3875, 0.695, None),  # 5
    (-3.5469, 0.798, (1.53, 55.8)),
    (-1.23669, 0.384, None),
    (-1.22091, 0.887, (1.53, 55.8)),
    (-150.4675, 0.26, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.519, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.92576, 1.49475e-02, -9.92941e-03, 1.52295e-02, -4.12073e-02, 8.56624e-09),
    3: (-8.40624, -9.64762e-03, -2.62043e-02, -2.03315e-02, -1.33917e-02, 6.09986e-09),
    4: (-0.997923, 1.91037e-01, -1.22388e-01, 3.66746e-02, 1.00499e-02, 6.14403e-09),
    5: (-0.0846317, 2.10949e-01, -3.00769e-02, -4.02428e-02, 4.82366e-02, 1.70368e-03),
    6: (2.53115, -1.03713e-03, -6.02191e-03, 9.84694e-03, -6.57267e-03, -1.79854e-03),
    7: (-1.01438, 2.30264e-02, -2.29706e-02, 3.4064e-02, -8.39133e-03, 7.53163e-05),
    8: (-0.952972, 3.3156e-02, 4.9219e-03, 3.20074e-03, -8.75061e-04, -5.93557e-06),
    9: (178.952, -1.34436e-02, -4.00758e-04, -1.5015e-04, 4.985e-06, 3.2308e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8503108B2/embodiment-1")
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
