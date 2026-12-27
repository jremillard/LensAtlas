"""US10365460B2/embodiment-4: miniature camera lens, 7 elements, 4.69 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.69 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.458, 0.319, (1.544, 55.9)),  # 1
    (3.022, 0.078, None),
    (1.936, 0.61, (1.544, 55.9)),
    (59.126, 0.021, None),
    (INF, 0.035, None),  # 5: stop
    (4.488, 0.232, (1.671, 19.3)),
    (2.266, 0.377, None),
    (-25.229, 0.466, (1.544, 56)),
    (-4.14, -0.03, None),
    (INF, 0.08, None),  # 10
    (-4.39, 0.218, (1.634, 23.8)),
    (-14.744, 0.354, None),
    (18.352, 0.512, (1.671, 19.3)),
    (-28.811, 0.626, None),
    (10.3, 0.7, (1.534, 55.9)),  # 15
    (2.044, 0.28, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.34859, -4.1118e-02, -1.3642e-02, -7.6409e-03, 9.9717e-03, -2.4112e-03, 1.3945e-04, 0.0),
    2: (-1.9075, -1.0342e-01, 8.0104e-05, 3.734e-02, -2.565e-02, 9.068e-03, -1.2685e-03, 0.0),
    3: (-1.0591, -3.1433e-02, 1.4558e-02, 2.1952e-02, -1.0742e-02, -3.2682e-03, 2.4205e-03, 0.0),
    4: (-89.099, 2.9757e-02, -5.2007e-02, 1.9698e-02, 5.4782e-03, -5.3353e-03, 1.2706e-03, 0.0),
    6: (-7.3508, -2.3965e-02, 2.2282e-02, -8.8469e-03, 1.989e-02, -5.7875e-03, -1.8964e-03, 0.0),
    7: (-15.588, 1.1898e-01, -1.4678e-01, 2.8781e-01, -3.2067e-01, 2.3199e-01, -6.7022e-02, 0.0),
    8: (-77.796, -5.4556e-02, 1.9067e-02, -1.1892e-01, 2.6551e-01, -2.9504e-01, 1.8686e-01, -4.9104e-02),
    9: (2.6854, 3.6348e-02, -2.019e-01, 3.7036e-01, -3.4458e-01, 1.7606e-01, -4.1589e-02, 0.0),
    11: (-8.8166, 3.5686e-02, -1.4731e-01, 3.2251e-01, -2.949e-01, 1.3603e-01, -2.7427e-02, 0.0),
    12: (20.0, -4.6109e-02, 1.9557e-02, 2.8462e-02, -3.5223e-02, 2.0784e-02, -4.7973e-03, 0.0),
    13: (-50.0, -1.1099e-01, 5.9054e-02, -1.32e-01, 1.3827e-01, -8.9998e-02, 3.1304e-02, -4.905e-03),
    14: (-1.0, -7.9075e-02, 4.7259e-02, -5.876e-02, 3.9664e-02, -1.5544e-02, 3.2723e-03, -2.8522e-04),
    15: (-22.083, -1.9385e-01, 1.0744e-01, -5.8107e-02, 2.3628e-02, -5.8463e-03, 7.8473e-04, -4.3775e-05),
    16: (-11.136, -5.3483e-02, 1.6294e-02, -4.377e-03, 7.2847e-04, -6.8888e-05, 2.7532e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10365460B2/embodiment-4")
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
