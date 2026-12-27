"""US8817391B2/embodiment-2: miniature camera lens, 4 elements, 2.99 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 100.0
STOP = 1
EPD = 2.99 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (1.58, 0.363, (1.542, 62.9)),
    (-10.633, 0.149, None),
    (81.367, 0.378, (1.633, 23.4)),
    (2.27, 0.256, None),  # 5
    (-98.269, 0.987, (1.535, 55.7)),
    (-0.733, 0.12, None),
    (-8.685, 0.302, (1.535, 55.7)),
    (0.878, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.545, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15269, -2.3609e-02, -7.0145e-03, -1.4697e-01, -1.2503e-01, 5.5467e-01, 4.5721e-01, -3.2283e+00),
    3: (-91.715, -2.9219e-02, -2.0351e-02, -2.9285e-01, 7.3092e-01, -5.8722e-01, -3.1971e-01, -1.3362e+00),
    4: (100.0, -2.5673e-02, -3.6805e-02, 4.2682e-02, 5.261e-02, 2.5147e-01, -9.7121e-02, -6.5668e-01),
    5: (1.6168, 1.2425e-02, -1.0576e-03, -2.3236e-02, 9.1609e-02, 2.3286e-03, -5.3219e-03, -5.7544e-02),
    6: (100.0, 2.2666e-03, 2.8053e-02, 5.6619e-02, -1.5619e-01, 2.6075e-01, -1.5138e-01, 2.1106e-02),
    7: (-4.0425, -1.8715e-01, 1.3494e-01, -9.0644e-02, 5.2528e-02, 2.1392e-02, -1.1737e-02, 2.125e-03),
    8: (-1.0, -1.9039e-01, -3.1179e-02, 1.1534e-01, -9.6877e-02, 4.6806e-02, -1.0081e-02, 6.2336e-04),
    9: (-7.8647, -1.7014e-01, 9.5296e-02, -4.5747e-02, 1.4445e-02, -3.4806e-03, 6.944e-04, -8.4449e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817391B2/embodiment-2")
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
