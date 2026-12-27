"""US9766432B2/embodiment-2: miniature camera lens, 3 elements, 2.057 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 800.0
STOP = 1
EPD = 2.057 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.256364, 0.512, (1.535, 56.07)),  # 1: stop
    (-3.896796, 0.257, None),
    (-0.849689, 0.348, (1.642, 22.455)),
    (-1.622565, 0.225, None),
    (0.855066, 0.596, (1.535, 56.07)),  # 5
    (0.988683, 0.184, None),
    (INF, 0.21, (1.515, 64.135)),
    (INF, 0.485, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.8543668, -1.85237e-01, 6.648515e+00, -2.085146e+02, 3.454832e+03, -3.462627e+04, 2.134099e+05, -7.912456e+05, 1.618173e+06, -1.402923e+06),
    2: (-50.0, -6.743225e-01, -1.248606e+00, 3.963763e+01, -5.793885e+02, 4.669191e+03, -2.262385e+04, 6.583015e+04, -1.060853e+05, 7.247224e+04),
    3: (0.8361153, -6.017233e-01, 4.9256e+00, -3.374586e+00, -1.793678e+02, 2.527606e+03, -1.516711e+04, 4.850963e+04, -8.162442e+04, 5.742924e+04),
    4: (-96.06588, -3.943839e+00, 3.223536e+01, -2.143038e+02, 1.083792e+03, -3.769143e+03, 8.777716e+03, -1.303191e+04, 1.109631e+04, -4.116041e+03),
    5: (-9.566282, -4.207809e-01, 3.728905e-01, 8.867358e-03, 1.812797e-01, -1.551975e+00, 2.576755e+00, -1.935997e+00, 7.046488e-01, -1.009718e-01),
    6: (-0.7570904, -7.299115e-01, 6.310904e-01, -1.196737e-01, -7.013291e-01, 1.125515e+00, -8.686918e-01, 3.745895e-01, -8.589537e-02, 8.140552e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9766432B2/embodiment-2")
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
