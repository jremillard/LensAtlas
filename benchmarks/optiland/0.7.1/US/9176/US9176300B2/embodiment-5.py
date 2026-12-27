"""US9176300B2/embodiment-5: wide-angle lens, 6 elements, 2.2 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.2 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.136, 0.5, (1.544, 55.9)),  # 1
    (2.016, 2.665, None),
    (-4.337, 2.008, (1.64, 23.3)),
    (-3.544, 0.05, None),
    (INF, 0.436, None),  # 5: stop
    (5.416, 1.359, (1.544, 55.9)),
    (-2.62, 0.607, None),
    (-6.136, 0.5, (1.847, 23.8)),
    (2.857, 0.005, None),
    (2.857, 1.988, (1.804, 46.5)),  # 10
    (-5.039, 0.158, None),
    (4.107, 0.4, (1.64, 23.3)),
    (2.617, 0.891, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.134, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.1541, 3.8522e-04, -5.1583e-06, -6.7867e-07, 9.0395e-08, 0.0, 0.0),
    2: (-0.60673, 4.6191e-03, -4.685e-04, 3.8253e-04, -5.4389e-05, 0.0, 0.0),
    3: (1.6408, -7.713e-03, 4.7042e-04, 6.0696e-04, -3.7312e-05, 0.0, 0.0),
    4: (-4.3443, 2.5786e-03, 1.4324e-03, 2.7411e-04, 3.5038e-04, 0.0, 0.0),
    6: (1.5634, 5.9646e-03, -2.9956e-03, 5.4099e-04, -3.872e-05, 0.0, 0.0),
    7: (0.012433, 1.93e-03, 1.031e-03, -1.4537e-04, 5.3552e-05, 0.0, 0.0),
    12: (-16.503, -3.4957e-02, -1.0512e-02, 5.8275e-03, -1.742e-03, 2.9026e-04, -1.8684e-05),
    13: (-1.7156, -5.4877e-02, 5.3837e-03, 1.2855e-03, -5.399e-04, 9.4559e-05, -6.0587e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176300B2/embodiment-5")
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
