"""US9904034B2/embodiment-3: miniature camera lens, 4 elements, 2.47 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 2.47 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.147, 0.382, (1.544, 56)),  # 1
    (3.547, 0.107, None),
    (INF, 0.252, None),  # 3: stop
    (-1.67, 0.2, (1.66, 20.4)),
    (-2.32, 0.408, None),  # 5
    (-3.226, 0.526, (1.544, 56)),
    (-0.916, 0.1, None),
    (4.814, 0.652, (1.607, 26.6)),
    (1.168, 0.369, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2718, 6.1673e-02, 2.5711e-01, -2.2368e-01, 9.456e-02, 9.8382e-01, 0.0, 0.0),
    2: (-68.242, 2.7534e-01, -3.9659e-01, 8.9401e-01, -3.162e-01, -1.0654e+00, 0.0, 0.0),
    4: (-2.0495, -9.8943e-02, -1.7631e-01, -5.4891e-01, 2.4038e+00, -6.0692e+00, 0.0, 0.0),
    5: (-2.295, 6.7612e-02, -1.0368e-01, -1.7195e-01, 1.6775e+00, -4.7409e+00, 4.4019e+00, 0.0),
    6: (6.2676, 8.7523e-02, -1.786e-01, 1.7397e-01, -4.3974e-02, -1.1049e-02, -2.2318e-02, 0.0),
    7: (-1.1497, 1.7602e-01, -3.3152e-01, 3.3316e-01, -2.2071e-01, 1.8278e-01, -9.2402e-02, 1.4922e-02),
    8: (-90.0, -1.016e-03, -1.4806e-01, 2.2228e-01, -1.5172e-01, 5.6411e-02, -1.0921e-02, 8.4893e-04),
    9: (-6.7673, -5.7649e-02, 3.1456e-02, -3.1985e-02, 2.6042e-02, -1.1909e-02, 2.6827e-03, -2.3374e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9904034B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
