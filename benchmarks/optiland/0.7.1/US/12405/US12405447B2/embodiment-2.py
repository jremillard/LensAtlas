"""US12405447B2/embodiment-2: wide-angle lens, 7 elements, 2.35 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.35 / 2.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.6707, 0.8, (1.734, 51.5)),  # 1
    (2.3978, 2.474, None),
    (-3.0758, 0.772, (1.544, 56)),
    (-5.3654, 0.972, None),
    (INF, 0.251, None),  # 5: stop
    (-11.0613, 0.907, (1.589, 61.1)),
    (-3.2426, 0.206, None),
    (19.9233, 1.085, (1.534, 55.9)),
    (-6.4966, -0.002, None),
    (INF, 0.462, None),  # 10
    (5.8727, 1.913, (1.734, 51.5)),
    (-5.3, 0.155, None),
    (-4.2838, 0.6, (1.946, 17.9)),
    (9.5573, 0.211, None),
    (8.6003, 0.709, (1.566, 37.4)),  # 15
    (-14.7405, 1.5, None),
    (INF, 0.7, (1.516, 64.1)),
    (INF, 0.674, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-1.98516, 2.8003133e-02, -3.3187805e-03, 1.6706247e-04, 2.4834684e-05, -1.0209787e-05, 1.6267085e-06, -8.4461354e-08, 0.0, 0.0),
    4: (-28.6221, 2.3735648e-02, 6.4808806e-03, -6.9635522e-04, -1.9996789e-03, 2.2454618e-03, -9.0578952e-04, 1.4126124e-04, 0.0, 0.0),
    6: (36.3892, 5.0994703e-03, -4.736449e-03, -3.4561713e-04, 7.5121807e-04, -4.3836732e-04, 1.1729417e-04, 0.0, 0.0, 0.0),
    7: (0.590375, 2.1529646e-02, -2.5146249e-02, 1.2295665e-02, -4.0875603e-03, 7.529542e-04, -5.306077e-05, 0.0, 0.0, 0.0),
    8: (-51.3379, 3.1424391e-02, -2.704427e-02, 1.4934377e-02, -5.8598868e-03, 1.5945517e-03, -2.7932539e-04, 2.8456772e-05, -1.3013201e-06, 0.0),
    9: (7.35385, 8.430964e-03, -9.5608481e-04, -1.973579e-04, 1.5016713e-04, -4.1906366e-05, 1.055105e-05, -1.7392832e-06, 1.5958555e-07, 0.0),
    15: (11.5161, -3.2613893e-03, -2.3990333e-03, 1.1436581e-03, -3.7617455e-04, -3.1056497e-05, 5.1421583e-05, -1.4130623e-05, 1.7281752e-06, -8.4047867e-08),
    16: (-87.576, 4.739483e-03, -1.968757e-03, 1.5209583e-03, -5.5837269e-04, 6.6293979e-05, 1.2263807e-05, -4.7547745e-06, 5.5775748e-07, -2.3693743e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12405447B2/embodiment-2")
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
