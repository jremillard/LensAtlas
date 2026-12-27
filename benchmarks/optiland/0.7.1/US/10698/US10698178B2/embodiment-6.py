"""US10698178B2/embodiment-6: telephoto lens, 6 elements, 12.01 mm, f/2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 12.01 / 2.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.0, 0.628, (1.545, 56.1)),  # 1
    (13.716, 0.184, None),
    (3.18, 2.265, (1.544, 56)),
    (64.001, 0.056, None),
    (INF, 0.383, None),  # 5: stop
    (-6.374, 0.469, (1.614, 26)),
    (2.997, 0.055, None),
    (2.233, 0.664, (1.544, 56)),
    (4.693, 0.426, None),
    (-13.786, 0.35, (1.582, 30.2)),  # 10
    (4.006, 0.055, None),
    (3.414, 0.683, (1.66, 20.4)),
    (-73.818, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.373, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.052, -1.3881e-03, 3.0109e-03, -2.0246e-03, 5.852e-04, -8.4507e-05, 6.0072e-06, -1.7267e-07),
    2: (-6.128, 8.2259e-04, 3.1808e-03, -3.4196e-03, 1.2262e-03, -2.0454e-04, 1.6159e-05, -4.9441e-07),
    3: (0.042987, -7.7639e-05, 1.694e-03, -2.3969e-03, 9.6187e-04, -1.8244e-04, 1.7861e-05, -8.084e-07),
    4: (-99.0, 9.2419e-03, -8.9891e-03, 6.0583e-04, 2.3046e-03, -9.7044e-04, 1.361e-04, -5.4835e-06),
    6: (-33.178, 1.1189e-01, -1.6062e-01, 1.2846e-01, -5.8813e-02, 1.5904e-02, -2.4497e-03, 1.7027e-04),
    7: (3.3649, 2.3904e-01, -4.5622e-01, 3.9655e-01, -1.6986e-01, 2.4344e-02, 7.3738e-03, -2.9829e-03),
    8: (1.2966, 7.7407e-02, -2.5759e-01, 2.4742e-01, -9.2435e-02, -1.0941e-02, 2.0241e-02, -4.8935e-03),
    9: (6.6973, -1.0326e-01, 1.3452e-01, -1.3739e-01, 1.8599e-01, -1.8498e-01, 9.1456e-02, -1.6453e-02),
    10: (99.0, -3.3465e-02, -1.402e-02, 1.3049e-01, -1.8136e-01, 1.0319e-01, -2.7486e-02, 3.175e-03),
    11: (-91.796, 2.0618e-01, -2.8604e-01, 1.2792e-01, 1.3263e-01, -1.9465e-01, 8.7264e-02, -1.3526e-02),
    12: (-8.7596, 4.6125e-02, 7.8007e-03, -2.7152e-01, 4.6307e-01, -3.421e-01, 1.1878e-01, -1.5858e-02),
    13: (-99.0, -2.7153e-02, 4.7392e-02, -1.0879e-01, 1.1983e-01, -6.838e-02, 1.9541e-02, -2.2191e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698178B2/embodiment-6")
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
