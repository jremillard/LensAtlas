"""US8743479B2/embodiment-4: miniature camera lens, 5 elements, 3.18 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.18 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.41957, 0.513, (1.569, 71.3)),  # 1
    (3.381, 0.088, None),
    (INF, 0.094, None),  # 3: stop
    (1.76412, 0.23, (1.64, 23.3)),
    (1.32518, 0.137, None),  # 5
    (14.9896, 0.494, (1.544, 55.9)),
    (-1.82814, 0.347, None),
    (-1.06545, 0.305, (1.64, 23.3)),
    (-0.98245, 0.043, None),
    (-45.4545, 0.749, (1.544, 55.9)),  # 10
    (1.37445, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.0628349, 3.06196e-03, 5.83453e-02, -9.95031e-02, 2.68971e-01, -2.50266e-01, 1.28587e-01, 0.0),
    2: (-20.0, -7.51857e-02, 1.32631e-01, 3.74908e-01, -1.49287e+00, 2.22463e+00, -1.35362e+00, 0.0),
    4: (-3.93736, -4.59255e-01, 1.13264e-01, -3.32304e-01, 5.98379e-01, -1.2964e-01, -2.03336e+00, 0.0),
    5: (-0.979654, -3.49822e-01, -5.10889e-02, 4.93364e-01, -4.94095e-01, -1.19399e+00, 9.97571e-01, 0.0),
    6: (-3.35126, 8.65503e-02, -4.42813e-02, 4.24904e-01, 5.58771e-02, -1.75993e+00, 2.41496e+00, -1.02108e+00),
    7: (0.868361, 3.65375e-02, -6.85988e-02, 3.94719e-02, 4.38203e-01, -6.02879e-01, 7.98787e-01, 0.0),
    8: (-1.15297, 4.09897e-01, -8.14522e-01, 4.8615e-01, -2.10638e-01, 4.76362e-01, -7.75542e-01, 2.16157e-01),
    9: (-0.648291, 4.68642e-01, -5.38333e-01, 2.2476e-01, 1.74374e-01, -8.60945e-02, -1.11467e-01, 6.39583e-02),
    10: (-1.0, -2.92986e-01, 5.04462e-02, 6.65874e-04, 3.24633e-02, -1.29266e-02, -1.7191e-02, 1.16598e-02),
    11: (-11.3906, -1.31707e-01, 7.12963e-02, -4.04165e-02, 1.40593e-02, -2.99235e-03, 2.78757e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743479B2/embodiment-4")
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
