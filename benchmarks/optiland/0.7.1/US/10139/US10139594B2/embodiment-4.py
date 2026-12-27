"""US10139594B2/embodiment-4: miniature camera lens, 4 elements, 9.07 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.07 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.054, 0.896, (1.515, 56.5)),  # 1
    (-10.438, -0.175, None),
    (INF, 0.245, None),  # 3: stop
    (-10.929, 2.7, (1.607, 26.6)),
    (11.177, 1.707, None),  # 5
    (25.39, 0.651, (1.66, 20.4)),
    (-32.258, 0.533, None),
    (-1.903, 0.43, (1.607, 26.6)),
    (-3.265, 0.958, None),
    (INF, 0.3, (1.51, 64.2)),  # 10
    (INF, 0.998, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3192, -9.8849e-04, 3.9763e-03, -8.8399e-03, 7.311e-03, -3.592e-03, 8.3063e-04, -7.1313e-05),
    2: (5.3544, -3.4092e-03, -2.9437e-03, 1.1507e-03, -8.3361e-04, 3.1932e-04, -3.9147e-05, 0.0),
    4: (25.481, 4.7673e-03, -1.4014e-04, 5.829e-04, -2.9761e-04, 3.9248e-04, -7.7933e-05, 0.0),
    5: (12.775, 1.3879e-03, 3.3014e-03, -2.5224e-03, 1.3061e-03, -2.1653e-04, 0.0, 0.0),
    6: (-90.0, -4.9379e-02, 1.8272e-03, -7.5672e-03, 2.2661e-03, -7.2849e-04, 1.9312e-04, 0.0),
    7: (90.0, -6.816e-02, 1.7859e-02, -6.0551e-03, 1.1533e-03, -9.1998e-05, 1.2551e-05, 0.0),
    8: (-0.81251, -4.148e-02, 9.5555e-02, -5.1082e-02, 1.5871e-02, -2.9936e-03, 3.1767e-04, -1.448e-05),
    9: (-0.22018, -6.7705e-03, 4.9619e-02, -2.5663e-02, 6.8455e-03, -1.0549e-03, 8.8737e-05, -3.095e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-4")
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
