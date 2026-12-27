"""US10495850B2/embodiment-10: miniature camera lens, 6 elements, 5.74 mm, f/2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.74 / 2.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.61, 0.777, (1.614, 26)),  # 1
    (6.979, 1.521, None),
    (4.656, 2.187, (1.544, 56)),
    (-7.62, 0.024, None),
    (INF, 0.258, None),  # 5: stop
    (-192.308, 0.4, (1.582, 30.2)),
    (2.804, 0.124, None),
    (4.202, 1.646, (1.511, 56.8)),
    (-2.593, 0.04, None),
    (2.632, 0.533, (1.544, 56)),  # 10
    (1.96, 1.662, None),
    (-18.658, 0.46, (1.566, 37.4)),
    (3.534, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.414, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.093411, -1.5273e-06, 1.9824e-07, -4.2149e-09, 0.0, 0.0, 0.0, 0.0),
    2: (-0.1642, -2.6211e-04, 7.332e-05, -2.6669e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-1.7433, -2.5909e-03, -2.6932e-05, -1.1039e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-0.38758, -1.6091e-03, -1.7343e-03, 4.0396e-05, 0.0, 0.0, 0.0, 0.0),
    6: (-90.0, -4.8624e-02, 2.0811e-02, -8.1665e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-0.78183, -5.8457e-02, 2.1525e-02, -6.573e-03, 2.4525e-03, -6.6203e-04, 0.0, 0.0),
    8: (-30.144, 3.9153e-02, -3.6405e-02, 1.8418e-02, -3.719e-03, 2.474e-04, 0.0, 0.0),
    9: (-0.5708, -9.8638e-03, 6.7003e-03, -7.2299e-03, 3.4427e-03, -9.0581e-04, 1.27e-04, 0.0),
    10: (-10.678, 2.903e-02, -2.8647e-02, 1.0336e-02, -3.2575e-03, 6.5945e-04, -5.7596e-05, 0.0),
    11: (-1.7569, -1.4411e-02, 2.1283e-03, -2.935e-03, 1.3096e-03, -2.6628e-04, 2.6787e-05, -1.1142e-06),
    12: (-90.0, -9.2242e-02, 3.3809e-02, -1.1191e-02, 3.0421e-03, -5.2691e-04, 5.1948e-05, -2.2452e-06),
    13: (-21.34, -3.9403e-02, 1.1227e-02, -2.6511e-03, 4.3839e-04, -4.6164e-05, 2.7548e-06, -6.9818e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10495850B2/embodiment-10")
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
