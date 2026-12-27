"""US8314999B1/embodiment-6: miniature camera lens, 4 elements, 3.83 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.83 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.52895, 0.513, (1.535, 56.3)),  # 1
    (-15.3676, -0.027, None),
    (INF, 0.073, None),  # 3: stop
    (8.1301, 0.648, (1.65, 21.4)),
    (2.42543, 0.638, None),  # 5
    (3.9249, 0.499, (1.535, 56.3)),
    (2.17676, 0.238, None),
    (2.37654, 0.836, (1.535, 56.3)),
    (1.82438, 0.4, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.26859, 1.41224e-01, -1.75031e-01, -8.93084e-02, -1.30822e-01, 2.20316e-01, 2.35874e-01, -3.42984e-01),
    2: (-1.0, -3.38394e-01, 3.73736e-01, -1.14529e-01, -1.43376e-01, 1.2232e-01, 9.72114e-02, -4.90819e-01),
    4: (-1.0, -2.36535e-01, 4.79449e-01, -8.89781e-02, 1.65594e-01, -5.04999e-01, 1.52551e-01, 2.26024e-01),
    5: (1.29575, -1.43249e-02, 1.95167e-01, -1.57301e-01, 2.50928e-01, -3.95636e-02, 2.69577e-01, -3.35041e-01),
    6: (-1.57211, -1.31714e-01, -8.8609e-02, 1.52146e-01, -1.50142e-01, 0.0, 0.0, 0.0),
    7: (-20.0, -1.03036e-01, 5.18869e-02, -3.83069e-02, 1.56975e-03, 2.50709e-03, -5.42322e-04, 0.0),
    8: (-0.0259529, -4.81091e-01, 4.57838e-01, -3.34667e-01, 1.27528e-01, -2.0212e-02, 6.84134e-04, 0.0),
    9: (-1.13775, -3.33373e-01, 2.30791e-01, -1.13932e-01, 3.00687e-02, -3.96736e-03, 2.11144e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8314999B1/embodiment-6")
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
