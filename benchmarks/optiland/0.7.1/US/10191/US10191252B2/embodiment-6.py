"""US10191252B2/embodiment-6: miniature camera lens, 8 elements, 4.2 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.344, None),  # 1: stop
    (1.638, 0.619, (1.515, 56.5)),
    (-5.759, 0.014, (1.485, 53.2)),
    (9.845, 0.25, (1.639, 23.5)),
    (5.296, 0.38, None),  # 5
    (-4.618, 0.408, (1.559, 40.4)),
    (-0.677, 0.034, (1.485, 53.2)),
    (-1.755, 0.33, (1.66, 20.4)),
    (-12.927, 0.426, None),
    (16.988, 0.434, (1.559, 40.4)),  # 10
    (-2.436, 0.594, None),
    (27.836, 0.412, (1.544, 56)),
    (1.407, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.388, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.3995, -1.4449e-02, 3.2193e-02, -6.6983e-02, 6.7546e-02, -2.7278e-02, 0.0, 0.0),
    3: (22.171, -4.8548e-02, 2.8071e-01, 1.7196e-01, -2.9222e-01, -1.8977e-04, 0.0, 0.0),
    4: (86.913, -1.0827e-01, 1.3005e-01, -1.1996e-01, 8.0454e-02, -7.7344e-02, 3.3836e-02, 0.0),
    5: (-1.0, -2.3022e-02, 1.7922e-02, -9.2928e-02, 1.3703e-01, -1.1662e-01, 3.8446e-02, 0.0),
    6: (-16.436, -5.1266e-02, -8.707e-02, -1.2703e-02, 2.1775e-02, -4.9965e-02, 4.2017e-02, 0.0),
    7: (-5.8248, 7.8332e-01, -7.4649e-01, -2.1497e+00, 5.6298e+00, -6.6361e+00, 3.9794e+00, -8.8087e-01),
    8: (-24.491, -6.389e-02, -1.0859e-01, -1.3931e-01, -2.447e-01, 9.5174e-01, -7.3439e-01, 1.6281e-01),
    9: (88.815, -2.0002e-01, 3.507e-01, -6.8616e-01, 8.1238e-01, -5.2958e-01, 1.8022e-01, -2.3982e-02),
    10: (89.961, -6.9092e-02, 1.0804e-01, -1.3705e-01, 7.9025e-02, -2.735e-02, 5.6132e-03, -5.2009e-04),
    11: (-28.649, -1.8419e-01, 2.8375e-01, -2.1514e-01, 8.5442e-02, -1.7896e-02, 1.8293e-03, -7.156e-05),
    12: (-90.0, -3.8459e-01, 3.0545e-01, -1.4779e-01, 4.4245e-02, -7.704e-03, 7.0906e-04, -2.659e-05),
    13: (-9.4596, -1.3415e-01, 7.78e-02, -2.9564e-02, 6.9356e-03, -9.8723e-04, 7.6946e-05, -2.4865e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 3: 4, 4: 6, 6: 8, 7: 10, 8: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10191252B2/embodiment-6")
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
