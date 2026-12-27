"""US10031318B2/embodiment-5: miniature camera lens, 6 elements, 6.48 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.48 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.604, None),  # 1: stop
    (1.796, 1.1, (1.544, 56)),
    (-7.234, 0.155, None),
    (20.009, 0.22, (1.66, 20.4)),
    (2.545, 0.527, None),  # 5
    (748.649, 0.23, (1.545, 55.9)),
    (3.59, 0.223, None),
    (3.549, 0.25, (1.635, 23.4)),
    (8.567, 1.033, None),
    (-18.036, 0.3, (1.545, 55.9)),  # 10
    (5.924, 0.269, None),
    (16.255, 0.7, (1.635, 23.4)),
    (10.575, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.423, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10527, -3.0251e-03, -1.0824e-03, 3.4227e-05, -2.4207e-04, 0.0, 0.0, 0.0),
    3: (23.549, 3.7541e-02, -3.2226e-03, 6.7503e-04, 8.8084e-04, 0.0, 0.0, 0.0),
    4: (-35.874, -6.9268e-02, 8.9142e-02, -5.7727e-02, 2.8282e-02, -7.4409e-03, 0.0, 0.0),
    5: (-6.4217, -4.1031e-02, 9.8495e-02, -6.689e-02, 5.8486e-02, -1.8536e-02, 0.0, 0.0),
    6: (-90.0, 4.4283e-02, -3.3992e-02, 6.6856e-02, -6.3953e-02, 5.3941e-02, -2.0305e-02, 0.0),
    7: (-18.101, 3.131e-02, -8.6299e-03, 8.8587e-02, -1.304e-01, 1.019e-01, -2.8955e-02, 0.0),
    8: (0.31751, -1.1091e-01, 6.801e-03, 1.7209e-01, -1.7417e-01, 6.7451e-02, -1.0923e-02, 0.0),
    9: (31.372, -5.0703e-02, -2.0185e-03, 1.2113e-01, -6.6737e-02, -3.7011e-03, 5.5253e-03, 0.0),
    10: (51.844, -1.0298e-02, -1.6727e-01, 1.5683e-01, -6.4102e-02, 1.2765e-02, -9.3407e-04, -1.4479e-05),
    11: (1.69, 2.2854e-03, -7.1562e-02, 2.6021e-02, -9.2101e-04, -7.9655e-04, 1.624e-06, 1.8871e-05),
    12: (27.17, -1.2235e-01, 2.0073e-01, -1.8635e-01, 8.681e-02, -2.1667e-02, 2.8006e-03, -1.4788e-04),
    13: (-90.0, -1.6561e-01, 1.4232e-01, -8.4171e-02, 2.8778e-02, -5.7442e-03, 6.3145e-04, -2.9459e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031318B2/embodiment-5")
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
