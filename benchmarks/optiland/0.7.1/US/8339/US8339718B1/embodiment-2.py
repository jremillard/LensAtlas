"""US8339718B1/embodiment-2: miniature camera lens, 5 elements, 3.91 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.91 / 2.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.15416, 0.504, (1.544, 55.9)),  # 1
    (-9.4403, -0.008, None),
    (INF, 0.18, None),  # 3: stop
    (-4.6284, 0.264, (1.634, 23.8)),
    (-18.7617, 0.544, None),  # 5
    (-3.2431, 0.284, (1.634, 23.8)),
    (-47.3934, 0.444, None),
    (4.95, 1.105, (1.544, 55.9)),
    (-1.15473, 0.449, None),
    (-1.77998, 0.345, (1.544, 55.9)),  # 10
    (3.1506, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.6203, 7.51491e-04, 1.16905e-02, -5.50998e-02, 2.71766e-02, -3.36566e-02, 5.15175e-03, 0.0),
    2: (-1.0, -3.2e-02, 2.65571e-02, -7.99375e-02, -3.75262e-02, 1.18791e-01, -5.35846e-02, 0.0),
    4: (-8.36861, -2.67673e-02, 1.33626e-01, -2.84867e-01, 2.66123e-01, -1.07113e-01, 8.38942e-02, 0.0),
    5: (-1.0, -4.80319e-02, 7.12903e-02, -1.37193e-01, 5.62849e-02, 3.27215e-02, 4.06114e-03, 0.0),
    6: (1.83412, -3.09115e-01, 8.26416e-02, -1.05323e-01, 1.19215e-01, -2.50721e-02, 5.01605e-04, 0.0),
    7: (-1.0, -2.97455e-01, 2.11783e-01, -1.27341e-01, 6.27075e-02, -7.4221e-03, -2.08977e-03, 0.0),
    8: (-1.0, -1.327e-01, 7.11211e-02, 8.69048e-03, -1.92184e-02, 6.47946e-03, -7.59677e-04, 0.0),
    9: (-0.755107, 9.05106e-02, -3.29365e-02, 3.54117e-02, -1.10288e-02, 1.20209e-03, -2.46164e-05, 0.0),
    10: (-2.80901, 1.08374e-01, -4.27944e-02, 7.56693e-03, -6.73075e-04, 5.45251e-05, -3.93913e-06, 4.78397e-08),
    11: (-9.81397, -4.99312e-02, 1.38888e-02, -5.18502e-03, 1.25034e-03, -1.74699e-04, 1.08934e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8339718B1/embodiment-2")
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
