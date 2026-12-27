"""US10295789B2/embodiment-2: miniature camera lens, 4 elements, 5.38 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.38 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.361, None),  # 1
    (INF, -0.361, None),  # 2: stop
    (1.637, 0.968, (1.535, 55.6)),
    (-17.974, 0.125, None),
    (33.342, 0.34, (1.65, 21.4)),  # 5
    (2.648, 1.487, None),
    (-17.375, 0.592, (1.65, 21.4)),
    (-3.833, 0.33, None),
    (-2.323, 0.3, (1.535, 55.6)),
    (-96.551, 0.48, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.441, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.5074, 3.6395e-02, 2.7819e-03, -1.2326e-03, 2.5138e-04, -7.1782e-04, 9.043e-04),
    4: (233.19, 5.1545e-03, 1.2066e-02, -6.7612e-03, 1.1407e-02, 4.0037e-03, -2.6092e-03),
    5: (494.53, 7.2428e-03, 2.2542e-02, -4.1454e-03, 1.697e-02, 6.2224e-03, -8.2061e-03),
    6: (1.471, 3.1538e-02, 2.1158e-02, 3.5636e-02, -2.7769e-02, 4.3302e-02, -4.7972e-03),
    7: (107.34, -6.1811e-02, 2.024e-02, -8.4543e-02, 5.5746e-02, -2.664e-02, 3.6981e-03),
    8: (4.5391, -1.7001e-02, 4.3422e-02, -8.5867e-02, 5.2711e-02, -1.5933e-02, 1.9679e-03),
    9: (0.55188, -1.1618e-02, 5.0709e-02, -5.8187e-02, 3.8078e-02, -1.1299e-02, 1.247e-03),
    10: (249.81, -4.4608e-02, -1.205e-03, 7.2496e-03, -2.533e-03, 2.8879e-04, -1.1628e-05),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295789B2/embodiment-2")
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
