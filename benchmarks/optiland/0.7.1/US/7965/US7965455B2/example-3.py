"""US7965455B2/example-3: miniature camera lens, 4 elements, 5.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.6 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (3.028, 0.908, (1.53, 55.8)),
    (-19.343, 0.408, None),
    (-105.349, 0.653, (1.649, 15)),
    (10.109, 0.9, None),  # 5
    (-3.428, 1.067, (1.53, 55.8)),
    (-1.424, 0.35, None),
    (13.691, 0.85, (1.53, 55.8)),
    (1.594, 0.75, None),
    (INF, 0.145, (1.518, 64.1)),  # 10
    (INF, 0.939, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.15, 3.971e-02, -2.532e-02, 8.104e-03, -2.511e-03, 0.0, 0.0, 0.0),
    3: (9.485, -2.456e-02, -6.203e-03, 4.22e-03, -1.718e-03, 0.0, 0.0, 0.0),
    4: (0.0, -1.67e-02, -4.256e-03, 9.533e-03, -1.96e-03, 0.0, 0.0, 0.0),
    5: (1.361, -3.411e-03, -1.758e-03, 2.888e-03, -3.009e-05, 0.0, 0.0, 0.0),
    6: (1.397, -9.966e-03, -5.801e-04, -8.434e-03, 2.82e-03, 0.0, 0.0, 0.0),
    7: (-4.117, -7.337e-02, 2.958e-02, -1.299e-02, 5.094e-03, -2.024e-03, 5.527e-04, -5.686e-05),
    8: (0.0, -5.366e-02, 1.56e-02, -3.106e-03, 3.671e-04, -2.013e-05, 0.0, 0.0),
    9: (-6.45, -2.777e-02, 5.456e-03, -7.957e-04, 5.992e-05, -1.974e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7965455B2/example-3")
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
