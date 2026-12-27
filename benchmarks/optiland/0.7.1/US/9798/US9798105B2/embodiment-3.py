"""US9798105B2/embodiment-3: wide-angle lens, 4 elements, 1.9 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.9 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.704, 2.348, (1.514, 56.8)),  # 1
    (6.137, 4.354, None),
    (8.051, 2.2, (1.66, 20.4)),
    (5.369, 0.084, None),
    (INF, 0.219, None),  # 5: stop
    (1.718, 1.123, (1.53, 55.8)),
    (-1.248, 0.178, None),
    (-17.452, 0.382, (1.65, 21.4)),
    (1.541, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.25, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.712, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-9.7118, 1.0433e-03, -2.109e-05, 2.3183e-07, -1.1326e-09),
    2: (-17.32, 1.8314e-02, -1.5539e-03, 1.5996e-04, 0.0),
    3: (-1.0, -2.0877e-02, -1.6524e-04, 2.9365e-04, -2.6867e-06),
    4: (31.087, -1.2523e-01, 6.8251e-02, -3.23e-02, -1.1006e-02),
    6: (-2.6127, -7.8151e-02, 3.9541e-02, -5.2084e-02, 0.0),
    7: (-1.7832, 4.4482e-02, -1.477e-01, 9.8461e-02, -3.9124e-02),
    8: (1.914, -1.3377e-01, 4.5182e-02, -1.2537e-02, 9.8031e-03),
    9: (-7.2133, -2.8894e-02, 4.3109e-02, -1.7424e-02, 2.8158e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798105B2/embodiment-3")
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
