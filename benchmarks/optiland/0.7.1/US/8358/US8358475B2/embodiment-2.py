"""US8358475B2/embodiment-2: miniature camera lens, 4 elements, 4.49 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.49 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.195, None),  # 1: stop
    (1.49111, 0.538, (1.544, 55.9)),
    (1.9139, 0.07, None),
    (1.90475, 0.253, (1.634, 23.8)),
    (2.25988, 0.91, None),  # 5
    (-0.81331, 0.393, (1.53, 55.8)),
    (-0.87131, 0.05, None),
    (1.52786, 0.458, (1.53, 55.8)),
    (1.45016, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 1.339, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.773684, 7.2609e-04, 4.33702e-02, 3.82962e-02, -2.71197e-01, 1.9339e-01, 1.39943e-01, -3.32217e-01),
    3: (-1.0, -6.40004e-01, 1.39135e-01, 5.3936e-01, -3.94918e-01, -1.98789e-01, -9.49336e-02, 1.9685e-01),
    4: (-1.0, -7.58472e-01, 1.2561e-01, 1.10914e+00, -6.61511e-01, -1.80119e-01, -5.28239e-01, 5.99525e-01),
    5: (-9.8776, -1.71701e-01, 1.66189e-01, 5.62443e-01, -7.27641e-01, 4.08541e-01, 1.53861e-02, -2.09721e-01),
    6: (-4.71989, -6.37771e-01, 5.43891e-01, -6.48104e-01, 4.78222e-01, 1.30774e-01, 1.72731e-01, -3.37538e-01),
    7: (-0.69111, -1.92678e-02, 4.65501e-02, -1.4089e-01, 1.67754e-01, 2.493e-02, -2.48886e-02, -1.12975e-02),
    8: (-14.1527, -6.74142e-02, 4.04117e-02, -1.23921e-02, 1.03005e-03, 2.64036e-04, -3.16242e-05, -2.95884e-06),
    9: (-10.7813, -8.49049e-02, 3.30183e-02, -7.79866e-03, 5.66904e-04, 4.24885e-05, 9.16497e-06, -2.65366e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358475B2/embodiment-2")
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
