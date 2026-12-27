"""US11106012B2/embodiment-3: wide-angle lens, 6 elements, 2.48 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.48 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.642, 0.388, (1.614, 26)),  # 1
    (-2.948, 0.046, None),
    (1.274, 0.377, (1.634, 21.5)),
    (1.089, 0.333, None),
    (INF, 0.12, None),  # 5: stop
    (4.578, 0.677, (1.544, 56)),
    (-1.928, -0.159, None),
    (INF, 0.392, None),
    (-4.569, 0.28, (1.627, 20.9)),
    (7.271, 0.177, None),  # 10
    (-5.618, 0.813, (1.544, 56)),
    (-0.632, 0.043, None),
    (2.343, 0.362, (1.544, 56)),
    (0.574, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-32.344, 1.3381e-01, -1.282e-01, 1.3365e-01, -1.0242e-01, 5.4759e-02, -1.945e-02, 4.379e-03, -5.708e-04, 3.2995e-05),
    2: (-68.839, 1.5692e-01, -2.7748e-01, 5.9102e-01, -8.2949e-01, 7.4915e-01, -4.2592e-01, 1.4645e-01, -2.7807e-02, 2.2393e-03),
    3: (-0.58112, 2.6647e-02, -4.1095e-01, 6.3293e-01, 2.4853e+00, -1.2609e+01, 2.5282e+01, -2.7317e+01, 1.5601e+01, -3.7e+00),
    4: (-0.7623, -1.8636e-01, 1.0687e+00, -3.869e+00, 1.5128e+01, -5.0458e+01, 1.6018e+02, -4.024e+02, 5.9987e+02, -3.6941e+02),
    6: (-16.36, -2.8148e-02, 2.9369e-01, -4.1436e+00, 2.8939e+01, -1.2605e+02, 3.3861e+02, -5.4657e+02, 4.874e+02, -1.8395e+02),
    7: (0.82517, -2.4067e-01, -1.8055e-01, 2.2368e+00, -1.1453e+01, 3.7246e+01, -7.7536e+01, 9.7721e+01, -6.8329e+01, 2.0557e+01),
    9: (-9.6653, -6.5332e-01, 4.221e-01, 4.1816e-02, -1.6901e+00, 1.1833e+01, -2.9569e+01, 3.4781e+01, -1.9835e+01, 4.4471e+00),
    10: (26.176, -4.7582e-01, 7.6989e-01, -1.823e+00, 3.4561e+00, -3.7714e+00, 2.3358e+00, -7.9412e-01, 1.2885e-01, -6.0742e-03),
    11: (1.4421, -8.2142e-02, 6.1193e-01, -2.0275e+00, 3.6541e+00, -3.9399e+00, 2.6517e+00, -1.0966e+00, 2.5486e-01, -2.5425e-02),
    12: (-4.3031, -3.953e-01, 8.2518e-01, -1.3048e+00, 1.5309e+00, -1.2087e+00, 6.2963e-01, -2.073e-01, 3.8801e-02, -3.1236e-03),
    13: (-2.4406, -2.0821e-01, 4.3897e-02, 5.5279e-02, -5.7166e-02, 2.5616e-02, -6.4255e-03, 9.2964e-04, -7.2649e-05, 2.3808e-06),
    14: (-4.3899, -1.2674e-01, 6.3126e-02, -1.9701e-02, 2.5585e-03, 3.7928e-04, -2.1195e-04, 3.6675e-05, -3.0296e-06, 9.9972e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106012B2/embodiment-3")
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
