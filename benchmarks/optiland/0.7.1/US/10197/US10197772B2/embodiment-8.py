"""US10197772B2/embodiment-8: camera lens, 5 elements, 5.49 mm, f/1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.49 / 1.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.15, 1.291, (1.883, 40.8)),  # 1
    (-57.808, 3.592, None),
    (-2.853, 2.042, (1.639, 23.5)),
    (-12.035, 0.08, None),
    (29.824, 3.98, (1.834, 37.3)),  # 5
    (-5.705, -0.338, None),
    (INF, 2.938, None),  # 7: stop
    (14.113, 2.973, (1.534, 55.9)),
    (-1.491, 0.28, None),
    (-0.952, 0.8, (1.639, 23.5)),  # 10
    (-2.007, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.106, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.9974, 2.6023e-03, -1.3231e-04, 0.0, 0.0),
    4: (11.853, 1.1932e-02, -7.537e-05, 0.0, 0.0),
    8: (10.511, 2.0596e-03, 1.2859e-05, -1.3837e-05, 8.9429e-07),
    9: (-4.7531, -4.8626e-03, 1.7037e-04, -6.3155e-06, 5.0382e-06),
    10: (-3.3244, -5.7811e-05, -6.5332e-04, 1.2759e-04, -2.4531e-06),
    11: (-8.2065, 1.9934e-04, 2.4154e-04, 1.1865e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-8")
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
