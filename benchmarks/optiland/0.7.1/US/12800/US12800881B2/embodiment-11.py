"""US12800881B2/embodiment-11: wide-angle lens, 6 elements, 3.11 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.11 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (-9.2412, 0.654, (1.544, 56)),  # 1
    (3.8722, 1.875, None),
    (INF, -0.144, None),  # 3: stop
    (5.0343, 1.812, (1.587, 28.3)),
    (-2.9741, 0.05, None),  # 5
    (-9.8039, 0.692, (1.669, 19.5)),
    (3.0026, 0.12, None),
    (5.1506, 1.769, (1.544, 56)),
    (4.7307, 0.154, None),
    (2.1216, 2.5, (1.544, 56)),  # 10
    (-2.8394, -0.989, None),
    (INF, 1.039, None),
    (2.8769, 0.893, (1.669, 19.5)),
    (1.4825, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.906, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (6.16043, 4.73499e-02, -1.48035e-02, 3.66916e-03, -6.33113e-04, 6.88935e-05, -4.19551e-06, 1.08635e-07, 0.0),
    2: (-36.6742, 1.31679e-01, -6.12799e-02, 2.9319e-02, -9.04903e-03, 1.58875e-03, -1.19755e-04, 0.0, 0.0),
    4: (7.53699, -2.97813e-03, 6.11838e-04, -3.9045e-03, 2.30209e-03, -7.31776e-04, 0.0, 0.0, 0.0),
    5: (-5.9076, -1.7565e-02, 4.78271e-03, -8.04083e-03, 2.57747e-03, -3.54803e-04, 0.0, 0.0, 0.0),
    6: (-90.0, -5.19122e-02, 1.75992e-02, -1.31818e-02, 3.78369e-03, -8.25776e-04, 9.50394e-05, 0.0, 0.0),
    7: (-0.825981, -5.08701e-02, 1.58582e-02, -4.05879e-03, 7.25471e-04, -7.31361e-05, 2.79377e-06, 0.0, 0.0),
    8: (0.0, -1.3205e-02, -3.22257e-03, 2.67714e-03, -6.10031e-04, 6.36341e-05, -2.60877e-06, 0.0, 0.0),
    9: (-0.845455, -8.9386e-02, 2.70417e-02, -9.1951e-03, 2.28856e-03, -3.49715e-04, 2.93612e-05, -1.00949e-06, 0.0),
    10: (-4.70832, -1.50886e-02, 4.86474e-03, -1.43222e-03, 8.97449e-05, 4.60248e-05, -1.13947e-05, 1.02093e-06, -3.29248e-08),
    11: (-0.440319, 3.42152e-02, -4.9929e-03, 4.61935e-05, 3.87653e-05, 9.19256e-06, -2.92442e-06, 2.6239e-07, -7.83128e-09),
    13: (-6.98061, -1.75695e-02, -2.57926e-03, 6.13771e-04, -3.20212e-06, -1.20659e-05, 1.57751e-06, -6.44428e-08, 0.0),
    14: (-3.47729, -2.19327e-02, 1.93355e-03, 3.92121e-04, -1.86567e-04, 3.35054e-05, -3.29473e-06, 1.75307e-07, -3.94763e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-11")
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
