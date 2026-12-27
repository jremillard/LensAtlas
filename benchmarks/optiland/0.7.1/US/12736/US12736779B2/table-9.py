"""US12736779B2/table-9: miniature camera lens, 8 elements, 6.262 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.262 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-88.746, 0.8, (1.7725, 49.62)),  # 1
    (4.626, 2.176, None),
    (-41.048, 3.0, (1.6561, 21.24)),
    (-9.12, 0.789, None),
    (INF, 1.174, None),  # 5: stop
    (27.254, 2.743, (1.7421, 49.25)),
    (-6.74, 0.157, None),
    (-8.372, 1.0, (1.6142, 25.6)),
    (26.869, 0.12, None),
    (-105.587, 3.0, (1.5365, 56.5)),  # 10
    (-6.533, 0.1, None),
    (10.294, 1.679, (1.6561, 21.24)),
    (5.391, 0.259, None),
    (16.791, 2.443, (1.5365, 56.5)),
    (104.738, 2.36, None),  # 15
    (15.15, 3.0, (1.5365, 56.5)),
    (-563.983, 0.8, None),
    (INF, 0.9, (1.5168, 64.17)),
    (INF, 2.9, None),
    (INF, 0.416, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.251e-04, 4.627e-06, -4.455e-07, 0.0),
    4: (0.0, 3.111e-05, -1.259e-06, -4.666e-07, 0.0),
    6: (0.0, -2.315e-04, 1.446e-07, -1.644e-11, 0.0),
    7: (0.0, 1.404e-03, -5.362e-05, 1.061e-06, 0.0),
    8: (0.0, 1.24e-03, -6.022e-05, 2.013e-06, -7.092e-08),
    9: (0.0, 7.535e-04, -1.944e-06, -4.65e-07, 0.0),
    10: (0.0, 3.036e-03, -6.192e-05, 4.366e-07, -1.08e-09),
    11: (0.0, 2.533e-03, -6.025e-05, 1.086e-06, 0.0),
    12: (0.0, -2.836e-03, 6.93e-05, -5.26e-07, 0.0),
    13: (0.0, -3.616e-03, 9.493e-05, -4.043e-06, 1.792e-07),
    14: (0.0, 3.546e-03, -1.836e-04, 7.701e-06, -1.462e-07),
    15: (0.0, 8.907e-04, 2.752e-05, 2.259e-06, -1.092e-07),
    16: (0.0, -5.09e-04, 1.969e-05, -1.973e-07, 0.0),
    17: (0.0, -3.169e-04, 8.522e-07, -8.011e-08, 2.13e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736779B2/table-9")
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
