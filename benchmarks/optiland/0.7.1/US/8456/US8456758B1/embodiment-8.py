"""US8456758B1/embodiment-8: miniature camera lens, 5 elements, 3.74 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.74 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.74511, 0.611, (1.53, 55.8)),
    (-7.7737, 0.114, None),
    (-3.0753, 0.233, (1.64, 23.3)),
    (-10.929, 0.28, None),  # 5
    (-7.7326, 0.241, (1.53, 55.8)),
    (-18.856, 0.393, None),
    (-2.96227, 0.524, (1.53, 55.8)),
    (-1.42134, 0.162, None),
    (2.6821, 0.836, (1.53, 55.8)),  # 10
    (1.06605, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.337, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.36266, 1.92062e-02, -7.50533e-02, 1.51423e-01, -2.98355e-01, 0.0, 0.0, 0.0),
    3: (1.0, -9.86153e-02, -2.45255e-01, 2.34786e-01, -2.40437e-01, 0.0, 0.0, 0.0),
    4: (-21.6601, -1.3578e-01, -2.84536e-02, 2.27791e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, 9.37126e-04, 4.29392e-02, -3.15188e-02, 2.34781e-03, 0.0, 0.0, 0.0),
    6: (-1.59522, -1.00356e-01, 1.77829e-02, 7.04923e-02, 0.0, 0.0, 0.0, 0.0),
    7: (0.714848, -2.4407e-02, -1.90875e-02, 2.15901e-02, 4.50515e-02, 0.0, 0.0, 0.0),
    8: (1.0, 2.0309e-01, -1.8947e-01, 1.13542e-01, -5.3648e-02, 1.13463e-02, 0.0, 0.0),
    9: (-1.70698, 8.58505e-02, -2.06838e-03, 3.37376e-03, -1.12385e-02, 7.85393e-03, -2.71094e-03, 3.0558e-04),
    10: (-18.48, -1.19138e-01, 6.03943e-02, -1.36419e-02, 1.63544e-03, -1.01775e-04, 1.97813e-06, 0.0),
    11: (-4.81347, -6.17602e-02, 2.31699e-02, -5.30315e-03, 6.66135e-04, -3.69324e-05, 3.58619e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-8")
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
