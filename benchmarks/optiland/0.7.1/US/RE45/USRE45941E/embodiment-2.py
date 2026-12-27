"""USRE45941E/embodiment-2: miniature camera lens, 5 elements, 5.372 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.372 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.035, 0.605, (1.497, 81.6)),  # 1: stop
    (-19.788, 0.233, None),
    (-4.221, 0.295, (1.6142, 25.58)),
    (13.376, 0.341, None),
    (3.098, 0.486, (1.5247, 56.26)),  # 5
    (4.14, 0.731, None),
    (-2.446, 0.818, (1.5247, 56.26)),
    (-1.493, 0.239, None),
    (3.31, 0.855, (1.5247, 56.26)),
    (1.488, 0.849, None),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.803, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.145, -7.452e-03, -1.617e-04, -1.335e-02, 4.383e-03, -9.221e-03, 4.483e-03, -3.834e-03),
    2: (0.0, 1.998e-02, -2.24e-02, -1.467e-02, -1.152e-02, 3.209e-03, 0.0, 0.0),
    3: (-1.602, 1.47e-01, -1.118e-01, 5.112e-02, -1.648e-02, -1.373e-02, 1.325e-02, 0.0),
    4: (0.0, 9.526e-02, -4.06e-02, 1.128e-02, 1.414e-02, -1.462e-02, 5.794e-03, 0.0),
    5: (-11.308, -4.356e-02, -4.909e-03, -2.662e-03, 2.513e-03, 0.0, 0.0, 0.0),
    6: (0.271, -4.106e-02, -3.596e-03, 3.64e-07, 6.811e-04, 0.0, 0.0, 0.0),
    7: (-0.334, 5.62e-02, -4.763e-02, 2.579e-02, -7.309e-03, 9.426e-04, 0.0, 0.0),
    8: (-0.653, 3.109e-02, -6.202e-03, -9.889e-04, 1.388e-03, -1.345e-04, 0.0, 0.0),
    9: (-12.446, -7.078e-02, 1.54e-02, -1.993e-03, 4.351e-05, 2.09e-05, 1.538e-06, -1.03e-08),
    10: (-4.788, -4.561e-02, 1.071e-02, -2.036e-03, 2.488e-04, -1.998e-05, 9.963e-07, -2.502e-08),
    12: (0.003209, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE45941E/embodiment-2")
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
