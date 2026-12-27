"""US9753259B2/embodiment-2: camera lens, 6 elements, 2.735 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.735 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.68576, 1.925649, (1.51633, 64.1)),  # 1
    (10.23352, 6.73208, None),
    (-87.4711, 2.680546, (1.565, 58)),
    (4.29011, 3.15605, None),
    (16.43326, 2.71495, (1.65, 21.4)),  # 5
    (-28.8397, 9.284019, None),
    (INF, 0.965764, None),  # 7: stop
    (10.60194, 4.246021, (1.497, 81.61)),
    (-6.4705, 0.0, None),
    (-6.4705, 0.3, (2.00178, 19.32)),  # 10
    (-9.25725, 1.936724, None),
    (7.51081, 8.536279, (1.565, 58)),
    (84.39847, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.67751, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.569562, 1.21609e-05, -7.5734e-07, 2.15335e-09, -1.8173e-11),
    4: (-0.726312, -2.24545e-04, 2.35611e-06, 4.21195e-08, -4.71613e-09),
    5: (-0.468219, 1.70195e-04, 3.18952e-06, 2.51224e-08, 1.58208e-09),
    6: (-35.841629, -2.22348e-05, 1.33616e-06, 3.89089e-08, 7.32386e-10),
    12: (-0.647875, -5.26069e-05, -1.40961e-07, -1.84368e-09, -2.59433e-09),
    13: (50.0, 2.50535e-03, -2.35354e-05, 3.01405e-06, -2.23096e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753259B2/embodiment-2")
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
