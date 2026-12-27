"""US9256054B2/embodiment-7: miniature camera lens, 6 elements, 2.87 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.87 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.69, 0.35, (1.603, 38)),  # 1
    (2.239, 0.14, None),
    (INF, -0.1, None),  # 3: stop
    (1.725, 0.295, (1.544, 55.9)),
    (3.638, 0.05, None),  # 5
    (1.891, 0.24, (1.639, 23.5)),
    (1.423, 0.152, None),
    (5.653, 0.34, (1.53, 55.8)),
    (-4.093, 0.321, None),
    (-2.659, 0.271, (1.65, 21.4)),  # 10
    (-9.136, 0.035, None),
    (1.188, 0.621, (1.535, 55.7)),
    (1.076, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.295, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.11309, -8.2804e-02, 5.9853e-02, -3.0258e-01, 8.4371e-01, -8.1464e-01, 2.9344e-01, 0.0),
    2: (5.7714, -1.4747e-01, -4.2938e-01, 1.1543e+00, 1.8512e-01, -2.9735e+00, 2.5139e+00, 0.0),
    4: (2.759, 5.2184e-02, -3.8874e-01, -5.4972e-02, 2.1456e+00, -2.7058e+00, -2.7188e+00, 0.0),
    5: (-16.899, -9.7362e-02, 1.3827e-01, -2.7835e+00, 4.0605e+00, 1.2499e+00, -5.9124e+00, 0.0),
    6: (-3.7395, -4.5704e-01, 8.6975e-02, -6.6119e-01, -1.7108e+00, 1.1536e+01, -1.0592e+01, 0.0),
    7: (-5.936, -9.5803e-02, 2.6059e-01, -2.7312e+00, 1.0185e+01, -1.6336e+01, 1.0784e+01, 0.0),
    8: (18.43, 5.5964e-02, -1.98e-01, 1.341e+00, -3.2194e+00, 8.0766e-02, 8.5715e+00, -8.7905e+00),
    9: (-23.484, 3.4542e-02, -6.6678e-01, 2.6922e+00, -5.0499e+00, 5.125e+00, -2.1027e+00, 0.0),
    10: (-43.093, 4.7119e-01, -2.5723e+00, 8.4665e+00, -2.2554e+01, 3.7861e+01, -3.4699e+01, 1.2833e+01),
    11: (-1.0, -4.0546e-01, 1.8772e+00, -5.5922e+00, 9.0062e+00, -8.1076e+00, 3.7736e+00, -7.0207e-01),
    12: (-20.361, -5.7968e-01, 3.0427e-01, -5.9857e-02, 5.9024e-03, 6.7336e-03, 3.6871e-04, -1.7389e-03),
    13: (-5.7376, -2.5417e-01, 1.5164e-01, -6.1027e-02, 8.7582e-03, 4.9373e-04, -1.2638e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9256054B2/embodiment-7")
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
