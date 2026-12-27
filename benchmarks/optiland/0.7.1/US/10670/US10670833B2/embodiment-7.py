"""US10670833B2/embodiment-7: wide-angle lens, 6 elements, 2.67 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.67 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.318, 1.921, (1.545, 56)),  # 1
    (2.521, 2.099, None),
    (-32.385, 3.661, (1.614, 26)),
    (-5.033, 0.046, None),
    (INF, 0.185, None),  # 5: stop
    (8.196, 0.686, (1.66, 20.4)),
    (3.471, 0.444, None),
    (5.879, 1.095, (1.534, 55.9)),
    (11.385, 0.403, None),
    (2.591, 2.657, (1.614, 26)),  # 10
    (-2.41, 0.531, None),
    (-1.093, 1.652, (1.559, 40.4)),
    (-1.956, 0.6, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.827, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.0183, -3.0922e-04, -1.6098e-06, 8.9513e-08, 6.0651e-09, 0.0, 0.0, 0.0),
    2: (0.0057591, -1.9798e-03, -1.0353e-04, -4.2122e-05, -1.3287e-06, 0.0, 0.0, 0.0),
    3: (50.795, 1.4769e-03, -1.4504e-04, -2.5422e-06, -2.4949e-06, 0.0, 0.0, 0.0),
    4: (0.74506, 1.5252e-04, -1.3917e-04, -3.3958e-04, -3.5024e-04, 0.0, 0.0, 0.0),
    6: (-26.369, -3.0602e-02, 2.7819e-03, -9.1288e-06, -2.1741e-04, 0.0, 0.0, 0.0),
    7: (1.9738, -5.5974e-02, 1.0696e-02, -4.7925e-03, 2.0065e-03, -4.9555e-04, 3.7819e-05, 0.0),
    8: (-54.009, 4.9298e-03, -5.6101e-03, 1.1513e-03, 5.1666e-04, -1.7499e-04, 1.4025e-05, -2.36e-07),
    9: (22.771, -6.695e-02, 2.0337e-02, -6.7849e-03, 1.5563e-03, -1.7027e-04, 5.9987e-06, 1.377e-06),
    10: (-7.5273, 8.3077e-03, -9.3158e-03, 3.5232e-03, -7.9571e-04, 1.1301e-04, -7.3605e-06, 0.0),
    11: (-0.42779, 5.0978e-02, -1.801e-02, 2.8901e-03, 1.1174e-04, -8.5412e-05, 8.5415e-06, 1.2567e-07),
    12: (-2.3217, 6.0573e-02, -5.5597e-02, 2.3558e-02, -5.4959e-03, 7.1486e-04, -4.8666e-05, 0.0),
    13: (-2.5633, 5.6966e-02, -2.4332e-02, 6.8101e-03, -1.1454e-03, 1.0993e-04, -5.6134e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10670833B2/embodiment-7")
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
