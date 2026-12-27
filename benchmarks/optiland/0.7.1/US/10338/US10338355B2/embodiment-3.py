"""US10338355B2/embodiment-3: miniature camera lens, 4 elements, 4.94 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.94 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.387, None),  # 1: stop
    (1.751, 0.745, (1.535, 55.9)),
    (6.589, 0.725, None),
    (-2.982, 0.432, (1.634, 20.4)),
    (-4.433, 0.323, None),  # 5
    (-2.679, 0.974, (1.567, 30.2)),
    (-1.015, 0.081, None),
    (-3.666, 0.978, (1.502, 56.5)),
    (1.737, 1.0, None),
    (INF, 0.175, (1.509, 64.2)),  # 10
    (INF, 0.549, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.68015, 2.3664e-02, -8.9769e-03, 3.5729e-02, -4.8855e-02, 3.5124e-02, -1.096e-02, 0.0),
    3: (-4.395, -3.1298e-05, 1.1523e-03, -2.2589e-02, 1.9124e-02, -1.1649e-02, 0.0, 0.0),
    4: (3.3612, -6.4709e-02, 6.1048e-02, -1.7787e-01, 1.6688e-01, -5.0134e-02, 0.0, 0.0),
    5: (-90.0, -1.6932e-01, 2.4655e-01, -3.0622e-01, 2.135e-01, -8.2031e-02, 1.8187e-02, 0.0),
    6: (2.7145, -1.544e-02, 3.495e-02, 4.4681e-02, -8.525e-02, 3.339e-02, -8.2519e-04, 0.0),
    7: (-4.2883, -1.7617e-01, 2.0381e-01, -1.5636e-01, 9.2674e-02, -4.0572e-02, 1.0385e-02, -1.0922e-03),
    8: (1.9604, 3.36e-02, -3.3549e-03, -1.7894e-03, 2.0933e-04, 7.6603e-05, -1.5038e-06, 0.0),
    9: (-12.947, -2.7765e-02, -2.0581e-03, 4.5118e-03, -1.9228e-03, 3.9125e-04, -3.9968e-05, 1.657e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10338355B2/embodiment-3")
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
