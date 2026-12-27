"""US11480757B2/embodiment-2: telephoto lens, 3 elements, 28.02 mm, f/3.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 28.02 / 3.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.63, None),  # 1: stop
    (6.003, 2.08, (1.565, 41.9)),
    (7.795, 0.982, None),
    (-23.292, 0.534, (1.596, 27)),
    (14.593, 0.493, None),  # 5
    (11.435, 1.465, (1.804, 46.5)),
    (-757.877, 2.0, None),
    (INF, 13.21, (1.676, 53.5)),
    (INF, 13.278, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.21316, -7.0712e-04, 6.3779e-05, -2.3011e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.8167e-03, 3.1113e-04, -8.3675e-06, 5.9202e-07, -9.5055e-08, 3.4903e-09, -3.2404e-11, -3.4366e-13),
    4: (-99.0, 2.09e-03, 5.8569e-05, -2.8622e-07, -3.8378e-07, 0.0, 0.0, 0.0, 0.0),
    5: (10.769, 4.6887e-03, -1.8663e-04, 6.3691e-07, -4.9581e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-2")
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
