"""US12287458B2/embodiment-6: camera lens, 5 elements, 16.03 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 16.03 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.077, None),  # 1: stop
    (3.168, 1.27, (1.544, 56)),
    (42.685, 0.1, None),
    (11.137, 0.27, (1.7, 17)),
    (5.79, 3.898, None),  # 5
    (-6.603, 0.27, (1.566, 37.4)),
    (10.818, 2.568, None),
    (-9.766, 1.596, (1.66, 20.4)),
    (-4.4, 0.1, None),
    (-23.209, 0.3, (1.544, 56)),  # 10
    (6.164, 0.5, None),
    (INF, 0.376, (1.517, 64.2)),
    (INF, 0.752, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.057369, 7.7086e-04, -4.4735e-05, 5.0564e-05, -4.9671e-06, -1.1864e-07, 6.5183e-08, 3.9134e-09, 0.0),
    3: (50.0, 2.0917e-03, 4.901e-04, -7.8366e-05, -6.7128e-06, 1.712e-06, 2.1031e-07, -3.6036e-08, 0.0),
    4: (6.3429, -1.1797e-03, 2.8039e-03, -9.8981e-04, 3.6235e-04, -9.3234e-05, 1.3592e-05, -8.0419e-07, 0.0),
    5: (1.5856, -2.9861e-04, 2.8656e-03, -9.0211e-04, 3.9944e-04, -9.4536e-05, 1.0837e-05, -1.2824e-07, 0.0),
    6: (9.1068, -1.7439e-02, 8.974e-03, -2.3699e-03, -2.4592e-04, 3.8573e-04, -1.0805e-04, 1.0458e-05, 0.0),
    7: (14.625, -1.5286e-02, 1.2108e-02, -5.1524e-03, 1.5156e-03, -2.8781e-04, 3.0376e-05, -1.3632e-06, 0.0),
    8: (4.8132, -9.5408e-03, 2.8119e-03, -5.5099e-04, 7.4234e-05, -6.0853e-06, 2.7215e-07, -4.9024e-09, 0.0),
    9: (-2.8781, -3.7433e-03, -5.0012e-03, 1.9517e-03, -3.8445e-04, 4.3506e-05, -2.822e-06, 9.7621e-08, -1.3901e-09),
    10: (22.001, -2.9852e-02, 1.8605e-05, 8.0166e-04, -1.6955e-04, 1.962e-05, -1.2775e-06, 4.3432e-08, -6.0165e-10),
    11: (-90.0, -2.8015e-02, 2.9924e-03, -3.8796e-04, 5.1328e-05, -3.9058e-06, 1.3397e-07, -7.404e-10, -3.9102e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287458B2/embodiment-6")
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
