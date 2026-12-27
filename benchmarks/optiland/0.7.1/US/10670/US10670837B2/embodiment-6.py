"""US10670837B2/embodiment-6: miniature camera lens, 7 elements, 3.51 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.51 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.49, None),  # 1: stop
    (1.786, 0.702, (1.545, 56)),
    (-200.0, 0.02, None),
    (1.985, 0.2, (1.669, 19.5)),
    (1.303, 0.531, None),  # 5
    (-45.246, 0.336, (1.544, 56)),
    (-12.488, 0.026, None),
    (4.204, 0.2, (1.669, 19.5)),
    (3.481, 0.222, None),
    (-7.896, 0.52, (1.544, 56)),  # 10
    (-3.341, 0.02, None),
    (-24.136, 0.434, (1.511, 56.8)),
    (-208.333, 0.08, None),
    (1.179, 0.59, (1.544, 56)),
    (0.989, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.255, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.38805, 5.6883e-04, -1.3704e-02, 3.278e-02, -4.7108e-02, 3.1828e-02, -8.3653e-03, 0.0),
    3: (-1.0, 5.6243e-02, -3.0835e-02, -1.1338e-02, 3.6486e-02, -2.268e-02, 3.5982e-03, 0.0),
    4: (-5.1405, -4.3923e-02, 1.1916e-01, -2.0808e-01, 2.2253e-01, -1.253e-01, 2.6456e-02, 0.0),
    5: (-3.2399, -2.1519e-02, 1.4715e-01, -2.3956e-01, 3.0243e-01, -2.0687e-01, 6.0794e-02, 0.0),
    6: (-90.0, 3.1478e-03, 1.5794e-02, -1.4892e-01, 2.2612e-01, -1.6175e-01, 4.6561e-02, 0.0),
    7: (21.194, 7.8744e-02, -2.1411e-01, 2.9196e-01, -3.6626e-01, 2.6916e-01, -7.7629e-02, 0.0),
    8: (-1.9465, -6.0388e-02, -1.0149e-01, 6.0404e-02, -4.8318e-02, -7.9759e-02, 1.4854e-01, -5.6673e-02),
    9: (-18.611, -8.3978e-02, 4.8903e-02, -8.0015e-02, -4.3001e-03, 5.3925e-02, -2.7773e-02, 4.4163e-03),
    10: (9.0923, -2.4702e-01, 3.4475e-01, -3.0324e-01, 1.6705e-01, -4.743e-02, 5.2488e-03, 0.0),
    11: (-0.11768, -4.0915e-01, 6.3335e-01, -6.8417e-01, 4.4824e-01, -1.5894e-01, 2.8371e-02, -2.0095e-03),
    12: (-46.615, 2.1065e-01, -1.862e-01, 6.3628e-02, -1.0821e-02, 9.2219e-04, -3.1466e-05, 0.0),
    13: (45.0, 2.4874e-01, -2.0643e-01, 8.6412e-02, -2.1964e-02, 3.3635e-03, -2.8956e-04, 1.0834e-05),
    14: (-5.3878, -1.9309e-01, 1.0849e-01, -3.3632e-02, 6.2501e-03, -6.8125e-04, 4.0323e-05, -1.0058e-06),
    15: (-4.0962, -1.1731e-01, 5.0859e-02, -1.7043e-02, 3.5459e-03, -4.0878e-04, 2.4561e-05, -6.1398e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10670837B2/embodiment-6")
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
