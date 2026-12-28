"""US12242134B2/table-9: wide-angle lens, 6 elements, 1.71 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 1.71 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (-19.907, 0.312, (1.545, 55.93)),  # 1
    (1.741, 0.35, None),
    (INF, -0.002, None),  # 3: stop
    (4.188, 0.608, (1.545, 55.93)),
    (-1.024, 0.033, None),  # 5
    (411.468, 0.261, (1.661, 20.37)),
    (2.066, 0.073, None),
    (12.729, 0.47, (1.567, 37.4)),
    (6.135, 0.11, None),
    (1.279, 0.609, (1.545, 55.93)),  # 10
    (-4.407, 0.183, None),
    (0.905, 0.347, (1.651, 21.52)),
    (0.602, 0.427, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.341, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (99.0, 6.68e-01, -1.29e+00, 3.32e+00, -7.72e+00, 1.37e+01, -1.7e+01, 1.34e+01, -6.1e+00, 1.24e+00),
    2: (2.26, 1.2e+00, -2.13e+00, 2.61e+01, -2.6e+02, 1.93e+03, -8.94e+03, 2.54e+04, -4.1e+04, 2.84e+04),
    4: (18.6, -4.28e-02, 1.82e+00, -6.29e+01, 9.77e+02, -9.14e+03, 4.95e+04, -1.43e+05, 1.69e+05, 0.0),
    5: (-0.0694, -2.25e-01, 1.17e+00, -5.05e+00, -3.42e+01, 3.69e+02, -1.48e+03, 2.87e+03, -2.24e+03, 0.0),
    6: (-99.0, -5.44e-01, 1.83e+00, -9.27e+00, 2.91e+01, -5.07e+01, 1.37e+01, 1.02e+02, -1.15e+02, 0.0),
    7: (-13.7, -1.7e-02, -7.26e-01, 4.74e+00, -1.71e+01, 3.84e+01, -5.27e+01, 4.08e+01, -1.35e+01, 0.0),
    8: (57.7, 2.76e-01, -1.15e+00, 4.2e+00, -1.1e+01, 1.9e+01, -2.06e+01, 1.26e+01, -3.35e+00, 0.0),
    9: (16.6, -7.36e-01, 1.4e+00, -4.33e+00, 1.08e+01, -1.76e+01, 1.73e+01, -9.13e+00, 1.99e+00, 0.0),
    10: (-4.46, -2.26e-01, 6.31e-01, -1.96e+00, 3.07e+00, -2.7e+00, 1.03e+00, 3.85e-02, -8.46e-02, 0.0),
    11: (-17.1, -2.58e-01, 1.73e+00, -5.29e+00, 8.73e+00, -8.84e+00, 5.45e+00, -1.86e+00, 2.71e-01, 0.0),
    12: (-6.13, -4.37e-01, -3.47e-01, 8.84e-01, -1.39e+00, 1.57e+00, -9.94e-01, 3.19e-01, -4.07e-02, 0.0),
    13: (-2.45, -6.32e-01, 6.98e-01, -5.75e-01, 3.34e-01, -1.28e-01, 3.02e-02, -4.02e-03, 2.33e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12242134B2/table-9")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
