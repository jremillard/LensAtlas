"""US10048466B2/embodiment-3: wide-angle lens, 6 elements, 2.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.753, 0.6, (1.729, 54.5)),  # 1
    (3.452, 10.336, None),
    (-41.186, 2.373, (1.634, 23.8)),
    (24.388, 0.1, None),
    (5.612, 4.0, (1.847, 23.8)),  # 5
    (4.537, 0.175, None),
    (INF, 0.1, None),  # 7: stop
    (5.104, 1.96, (1.754, 52.3)),
    (82.169, 0.1, None),
    (4.53, 3.628, (1.62, 60.3)),  # 10
    (-4.201, 0.108, None),
    (-4.816, 0.6, (1.66, 20.4)),
    (28.437, 1.217, None),
    (INF, 0.85, (1.517, 64.2)),
    (INF, 1.857, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-20.0, -5.6409e-05, 3.1076e-07, 0.0),
    2: (-0.53838, 6.7159e-05, 2.5432e-06, 0.0),
    3: (-20.0, 1.3637e-03, 2.6743e-05, -6.1896e-07),
    4: (10.0, 1.8849e-03, 5.616e-05, 7.7362e-08),
    12: (2.539, -6.5429e-03, 1.2512e-03, 0.0),
    13: (-20.0, -2.7501e-03, 1.2963e-03, -4.0331e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10048466B2/embodiment-3")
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
