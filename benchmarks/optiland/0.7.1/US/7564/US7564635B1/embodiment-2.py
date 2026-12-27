"""US7564635B1/embodiment-2: miniature camera lens, 3 elements, 3.04 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.04 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (1.27257, 0.355, (1.544, 55.9)),
    (2.72255, 0.692, None),
    (-1.35999, 0.424, (1.544, 55.9)),
    (-1.24471, 0.05, None),  # 5
    (1.04656, 0.35, (1.544, 55.9)),
    (0.95836, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.401, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.389305, 6.14447e-02, 7.71456e-02, -1.13448e-02, 0.0, 0.0),
    3: (20.8228, -1.07163e-03, -5.47057e-01, 2.93527e+00, -9.1934e+00, 0.0),
    4: (-0.378636, 3.70316e-01, 1.42616e-01, -2.20086e+00, 5.62154e+00, -4.81422e+00),
    5: (-2.89933, 6.58893e-02, -4.88203e-03, -2.83119e-02, 3.78583e-01, -3.71796e-01),
    6: (-1.29472, -2.76837e-01, 3.34275e-02, -1.2731e-04, 4.82019e-02, -6.91957e-02),
    7: (-1.91756, -2.50759e-01, 1.03315e-01, -4.4082e-02, 1.64415e-03, -1.82834e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7564635B1/embodiment-2")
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
