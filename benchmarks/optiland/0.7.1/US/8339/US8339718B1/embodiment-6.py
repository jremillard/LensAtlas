"""US8339718B1/embodiment-6: miniature camera lens, 5 elements, 4.11 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.11 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.36293, 0.595, (1.544, 55.9)),  # 1
    (19.1939, 0.028, None),
    (INF, 0.096, None),  # 3: stop
    (-3.3327, 0.264, (1.64, 23.3)),
    (-9.779, 0.441, None),  # 5
    (-3.1601, 0.264, (1.634, 23.8)),
    (-8.881, 0.293, None),
    (-4.4248, 1.039, (1.544, 55.9)),
    (-0.88642, 0.371, None),
    (-1.1628, 0.345, (1.544, 55.9)),  # 10
    (8.5179, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.529073, 2.22092e-02, -4.79115e-03, 2.60836e-02, -8.33368e-02, -3.71644e-02, -3.3371e-04, 0.0),
    2: (3.0, -7.98842e-02, -4.01038e-02, 4.28402e-02, -1.22322e-01, 1.21917e-01, -3.06454e-02, 0.0),
    4: (-10.0, 1.92498e-02, 1.43875e-01, -1.38667e-01, 2.71316e-01, -1.12858e-01, 1.88828e-02, 0.0),
    5: (-1.0, 1.09408e-01, 1.69076e-01, -1.19296e-01, 1.94973e-01, 5.36682e-02, 4.54331e-02, 0.0),
    6: (-1.11903, -3.677e-01, 4.69291e-02, -1.28534e-01, 2.4202e-02, -2.88029e-02, -7.91448e-03, 0.0),
    7: (-1.0, -3.17386e-01, 1.9522e-01, -1.17895e-01, 7.48731e-02, -4.88303e-03, -6.46124e-03, 0.0),
    8: (1.73354, -2.03887e-01, 1.20991e-01, 1.13854e-02, -2.60132e-02, 1.89459e-03, 1.34799e-03, 0.0),
    9: (-0.763796, 1.22556e-01, -5.001e-02, 3.73564e-02, -1.07269e-02, 1.32791e-03, 1.41239e-04, 0.0),
    10: (-2.78565, 8.29588e-02, -4.24633e-02, 8.17172e-03, -5.81112e-04, 5.15088e-05, -3.02971e-06, -6.85169e-07),
    11: (-1.0, -1.42881e-02, -5.72857e-03, 1.15569e-03, -4.38947e-05, -1.52056e-05, -2.18617e-08, 2.66285e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8339718B1/embodiment-6")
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
