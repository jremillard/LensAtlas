"""US12345951B2/embodiment-1: wide-angle lens, 8 elements, 3.35 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent
EPD = 3.35 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.87, 0.5, (1.77, 50)),  # 1
    (5.64, 2.42, None),
    (10.05, 0.5, (1.5, 80)),
    (3.77, 4.29, None),
    (-6.01, 1.41, (1.5, 90)),  # 5
    (-11.62, 0.1, None),
    (90.51, 1.94, (1.8, 26)),
    (-12.95, 0.55, None),
    (INF, 0.66, None),  # 9: stop
    (12.42, 2.5, (1.5, 90)),  # 10
    (-12.42, 0.38, None),
    (10.44, 1.95, (1.6, 70)),
    (-19.43, 0.44, None),
    (-14.3, 0.53, (2, 18)),
    (14.3, 1.32, None),  # 15
    (11.25, 2.38, (1.8, 50)),
    (-16.25, 5.63, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.426, -5.5e-04, 1.34e-05, -4.15e-07),
    17: (0.454, 2.82e-04, 5.62e-06, -1.51e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12345951B2/embodiment-1")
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
