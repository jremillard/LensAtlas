"""US9995908B2/embodiment-3: miniature camera lens, 4 elements, 3.43 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.43 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.221, None),  # 1: stop
    (1.515, 0.776, (1.544, 55.9)),
    (10.068, 0.354, None),
    (-2.15, 0.352, (1.66, 20.4)),
    (-18.964, 0.046, None),  # 5
    (INF, 0.152, None),
    (1.81, 0.435, (1.544, 55.9)),
    (228.178, 0.659, None),
    (1.668, 0.345, (1.544, 55.9)),
    (0.99, 0.5, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2479, -2.0726e-02, 4.0401e-01, -1.5888e+00, 3.1008e+00, -3.0551e+00, 1.1559e+00, 0.0),
    3: (56.812, -1.5198e-01, 2.6411e-01, -1.2669e+00, 2.2081e+00, -1.8188e+00, 5.6725e-01, 0.0),
    4: (-37.073, -7.8523e-01, 1.5861e+00, -3.2543e+00, 5.3469e+00, -4.4747e+00, 1.4006e+00, 0.0),
    5: (-89.999, -4.7198e-01, 3.5212e-01, 6.1421e-01, -1.5187e+00, 1.6395e+00, -6.4596e-01, 0.0),
    7: (-7.4436, -9.958e-02, -2.6028e-01, 5.9691e-01, -5.8819e-01, 3.1426e-01, -8.9883e-02, 1.0905e-02),
    8: (90.0, 9.0004e-02, -3.7174e-01, 4.5925e-01, -2.9291e-01, 1.0515e-01, -2.0389e-02, 1.6463e-03),
    9: (-4.9437, -3.5157e-01, 2.3387e-02, 1.0734e-01, -5.6397e-02, 1.292e-02, -1.4522e-03, 6.5232e-05),
    10: (-3.5572, -2.4204e-01, 9.68e-02, -2.3376e-02, 2.6831e-03, 1.368e-04, -6.2565e-05, 3.9855e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9995908B2/embodiment-3")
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
