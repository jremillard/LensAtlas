"""US10012819B2/embodiment-9: miniature camera lens, 6 elements, 7.399 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.399 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.295, None),  # 1: stop
    (3.702501493, 0.784, (1.545, 55.96)),
    (11.79436465, 0.0, None),
    (INF, 0.332, None),
    (12.89420809, 0.35, (1.661, 20.36)),  # 5
    (7.087625477, 0.467, None),
    (-37.17412685, 0.503, (1.545, 55.96)),
    (-68.16253762, 0.129, None),
    (2.617050256, 0.453, (1.545, 55.96)),
    (3.249856206, 1.181, None),  # 10
    (-4.082168571, 0.941, (1.545, 55.96)),
    (-2.17359609, 1.11, None),
    (6.971700561, 0.845, (1.661, 20.36)),
    (2.459499442, 0.682, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-6.508112, 1.273324e-02, -6.462594e-03, 2.81057e-03, -1.33194e-03, 3.101903e-04, -3.629439e-05, 1.566179e-06, 1.181645e-09),
    3: (0.0, -1.094692e-02, -1.073669e-02, 7.82156e-03, -3.174028e-03, 7.500453e-04, -9.788576e-05, 5.310032e-06, 0.0),
    5: (0.0, -1.300421e-02, -9.138661e-03, 1.130471e-02, -4.191587e-03, 8.525716e-04, -9.767712e-05, 4.902567e-06, 0.0),
    6: (6.939706, -4.449145e-03, -7.094891e-03, 7.765565e-03, -2.625014e-03, 4.586588e-04, -4.312414e-05, 1.630507e-06, 0.0),
    7: (0.0, 3.641959e-02, -2.108604e-02, 7.494658e-03, -1.544895e-03, 7.41737e-05, 2.819345e-05, -3.210528e-06, 0.0),
    8: (0.0, 4.922723e-04, 3.429342e-03, -2.745866e-03, 6.472627e-04, -2.429457e-05, -1.773517e-05, 2.581348e-06, 0.0),
    9: (-1.732516, -3.670624e-02, 1.606582e-02, -6.99677e-03, 1.948181e-03, -3.327089e-04, 3.111344e-05, -1.247747e-06, 0.0),
    10: (0.0, -1.929879e-02, 1.893243e-03, -8.287689e-04, 1.870721e-04, -2.478458e-05, 1.566807e-06, -3.730085e-08, 0.0),
    11: (-0.112463, 1.306225e-03, 4.571132e-04, 9.836199e-05, 1.622126e-05, -9.850442e-06, 1.109624e-06, -3.806589e-08, 0.0),
    12: (-1.719462, -6.962258e-04, -5.493006e-04, 1.389229e-04, 4.18527e-05, -8.624214e-06, 5.103251e-07, -9.39207e-09, 0.0),
    13: (-89.86185, -8.275975e-03, 8.531551e-04, -7.76542e-05, 5.534483e-06, -2.493124e-07, 6.150002e-09, -6.331768e-11, 0.0),
    14: (-7.422109, -6.600149e-03, 6.286339e-04, -5.05189e-05, 2.693723e-06, -8.908288e-08, 1.630523e-09, -1.248034e-11, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012819B2/embodiment-9")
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
