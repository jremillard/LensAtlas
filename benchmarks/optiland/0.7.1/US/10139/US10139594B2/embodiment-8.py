"""US10139594B2/embodiment-8: camera lens, 4 elements, 11.82 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.82 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.516, None),  # 1: stop
    (2.966, 1.657, (1.544, 55.9)),
    (-13.527, 0.07, None),
    (-7.284, 2.041, (1.607, 26.6)),
    (12.515, 0.546, None),  # 5
    (-11.154, 0.582, (1.65, 21.5)),
    (-6.915, 0.092, None),
    (-3.947, 0.43, (1.544, 55.9)),
    (-17.119, 0.701, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 4.635, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.045909, -5.254e-03, 2.2548e-03, -3.0153e-03, 1.4936e-03, -4.676e-04, 6.9137e-05, -4.2447e-06),
    3: (18.465, -3.208e-02, 5.9174e-02, -4.8433e-02, 1.8234e-02, -3.3423e-03, 2.4235e-04, 0.0),
    4: (5.3121, -1.2353e-02, 5.567e-02, -4.5805e-02, 1.7713e-02, -3.3269e-03, 2.5157e-04, 0.0),
    5: (78.918, 1.3319e-02, 1.659e-02, -1.8974e-02, 1.2876e-02, -3.2128e-03, 0.0, 0.0),
    6: (45.63, -2.4918e-02, 6.571e-03, -7.2176e-03, -4.0606e-03, 8.2959e-03, -3.2118e-03, 0.0),
    7: (4.5453, -4.4562e-03, -1.8978e-02, -5.0662e-03, 1.7525e-02, -8.3175e-03, 1.1444e-03, 0.0),
    8: (1.4327, 3.1751e-02, -5.559e-02, 4.033e-02, -1.1778e-02, 1.754e-03, -1.3682e-04, 4.7803e-06),
    9: (31.698, 5.3115e-03, -1.8032e-02, 1.844e-02, -1.0918e-02, 3.5372e-03, -5.3443e-04, 2.9669e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-8")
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
