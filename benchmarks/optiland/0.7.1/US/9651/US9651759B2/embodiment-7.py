"""US9651759B2/embodiment-7: miniature camera lens, 6 elements, 3.44 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.44 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.73, 0.522, (1.535, 55.7)),  # 1
    (-22.266, 0.106, None),
    (INF, 0.1, None),  # 3: stop
    (2.743, 0.513, (1.544, 55.9)),
    (-4.507, 0.1, None),  # 5
    (2.313, 0.18, (1.64, 23.3)),
    (1.316, 0.558, None),
    (-6.832, 0.473, (1.544, 55.9)),
    (-1.72, 0.254, None),
    (-1.021, 0.446, (1.661, 20.4)),  # 10
    (-1.429, 0.132, None),
    (1.154, 0.564, (1.544, 55.9)),
    (0.848, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.194, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, -7.0323e-02, 1.1254e-02, -3.4903e-02, 4.9095e-02, -2.3792e-02, 3.4854e-03, 0.0),
    2: (-80.831, -1.375e-01, 6.0854e-02, 1.2836e-02, -1.4779e-02, 0.0, 0.0, 0.0),
    4: (-5.3686, -5.0373e-02, -2.975e-02, 1.3016e-01, -9.4092e-02, 0.0, 0.0, 0.0),
    5: (-7.9993, -1.0528e-01, 1.1434e-01, -5.6984e-02, -4.9244e-02, 6.7473e-02, -3.6385e-02, 0.0),
    6: (-30.756, -1.3882e-01, 1.8155e-01, -1.8337e-02, -1.2863e-01, 6.1823e-02, -4.4566e-05, 0.0),
    7: (-8.5385, 1.8332e-02, -1.6457e-02, 1.4282e-01, -2.0036e-01, 1.0421e-01, -2.1189e-02, 0.0),
    8: (15.508, -9.0103e-02, -3.3832e-03, -8.4255e-03, -4.7458e-03, 1.3369e-02, 6.7531e-02, -4.6265e-02),
    9: (0.46558, -3.2723e-02, -2.3859e-02, 2.6908e-02, 3.1192e-02, -6.7333e-03, -1.1941e-03, 0.0),
    10: (-5.7831, -1.2404e-01, -1.8293e-02, 1.2734e-01, -4.696e-02, -8.469e-03, 2.3847e-03, 5.4088e-04),
    11: (-0.3162, 8.4434e-02, -3.8027e-02, 1.2866e-02, 1.0154e-02, -1.7348e-03, -2.309e-03, 5.9141e-04),
    12: (-6.8539, -1.6738e-01, 6.4983e-02, -3.9178e-02, 2.0834e-02, -5.9698e-03, 8.23e-04, -4.2732e-05),
    13: (-3.9331, -8.4305e-02, 3.2449e-02, -1.0594e-02, 2.3777e-03, -3.6717e-04, 3.3552e-05, -1.2979e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9651759B2/embodiment-7")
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
