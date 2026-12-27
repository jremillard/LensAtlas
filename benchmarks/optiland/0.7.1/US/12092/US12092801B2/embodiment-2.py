"""US12092801B2/embodiment-2: telephoto lens, 8 elements, 10.6 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 10.6 / 3.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.8176, 1.2181, (1.618, 63.39)),  # 1
    (-67.262, 0.03, None),
    (-361.9627, 0.354, (1.755, 27.58)),
    (14.0584, 0.5768, None),
    (15.0868, 0.6, (1.544, 56.11)),  # 5
    (5.7149, 1.1742, None),
    (8.516, 0.862, (1.671, 19.24)),
    (16.5376, 19.3615, None),
    (8.6527, 1.0, (1.618, 63.39)),
    (-34.8295, 0.03, None),  # 10
    (6.6306, 1.0, (1.658, 50.88)),
    (17.1027, 0.2353, None),
    (682.395, 1.5415, (1.717, 29.62)),
    (4.7746, 0.4621, None),
    (INF, 0.5, None),  # 15: stop
    (12.2451, 0.8741, (1.544, 56.11)),
    (256.8898, 11.5277, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.9476, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -2.3e-03, 9e-05),
    6: (0.0, -2.73e-03, 8e-05),
    7: (0.0, -7e-04, 3e-05),
    8: (0.0, -7.7e-04, 4e-05),
    16: (0.0, -2.6e-04, -1e-05),
    17: (0.0, -1.9e-04, -1e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12092801B2/embodiment-2")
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
