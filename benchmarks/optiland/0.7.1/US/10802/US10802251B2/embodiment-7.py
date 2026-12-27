"""US10802251B2/embodiment-7: camera lens, 5 elements, 10.44 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.44 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.891, 1.426, (1.545, 56)),  # 1
    (54.201, 0.113, None),
    (INF, 0.105, None),  # 3: stop
    (-5.173, 1.304, (1.584, 28.2)),
    (-11.95, 0.232, None),  # 5
    (10.999, 1.072, (1.671, 19.5)),
    (2.541, 0.284, None),
    (7.69, 0.417, (1.671, 19.5)),
    (19.029, 0.201, None),
    (2.778, 0.675, (1.671, 19.5)),  # 10
    (3.874, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.259, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.5605, -3.3092e-03, -2.7554e-03, 1.5147e-03, -7.8957e-04, 1.6528e-04, -1.7197e-05, 0.0),
    2: (-50.0, 1.7725e-02, -8.8091e-03, 3.6658e-03, -1.7776e-03, 3.6479e-04, -2.5985e-05, 0.0),
    4: (-0.10916, 5.4493e-02, -2.2919e-02, 9.5051e-03, -2.6825e-03, 3.9679e-04, -2.1197e-05, 0.0),
    5: (-40.947, 7.1704e-02, -4.6833e-02, 1.8748e-02, -1.4308e-03, -7.4941e-04, 2.0002e-04, 0.0),
    6: (-14.554, 4.7464e-03, -2.6293e-02, 7.7305e-03, 2.1325e-03, -1.4084e-03, 2.1308e-04, 0.0),
    7: (-2.0941, -8.5528e-02, 4.2265e-02, -1.6526e-02, 2.2076e-03, -3.8099e-04, 1.3227e-04, 0.0),
    8: (2.0524, -1.0911e-01, 7.7378e-02, -1.0401e-02, -1.1588e-02, 2.6692e-03, 4.8804e-04, -1.2006e-04),
    9: (-29.094, -1.052e-01, 9.9634e-02, -2.012e-02, -1.3446e-02, 7.9346e-03, -1.5428e-03, 1.0579e-04),
    10: (-0.81502, -5.8998e-02, 5.1556e-02, -2.6835e-02, 8.9433e-03, -1.8523e-03, 2.1285e-04, -1.0297e-05),
    11: (-0.91382, -6.3969e-03, -7.4863e-03, 8.5088e-03, -3.7056e-03, 9.1649e-04, -1.3001e-04, 8.0708e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-7")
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
