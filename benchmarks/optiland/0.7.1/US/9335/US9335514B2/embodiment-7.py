"""US9335514B2/embodiment-7: wide-angle lens, 5 elements, 1.16 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.16 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.659, 0.963, (1.53, 55.8)),  # 1
    (1.736, 0.558, None),
    (INF, -0.009, None),  # 3: stop
    (2.341, 0.454, (1.544, 55.9)),
    (-0.801, 0.03, None),  # 5
    (95.088, 0.18, (1.639, 23.5)),
    (1.345, 0.045, None),
    (30.529, 0.699, (1.544, 55.9)),
    (-0.547, 0.03, None),
    (1.042, 0.28, (1.639, 23.5)),  # 10
    (0.425, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 8.8097e-02, 2.6028e-02, -7.4141e-02, 8.3869e-02, -4.9627e-02, 1.5442e-02, -1.9323e-03),
    2: (-11.256, 5.6624e-01, 3.9573e+00, -4.3872e+01, 3.1122e+02, -1.1931e+03, 2.3957e+03, -1.9231e+03),
    4: (-16.814, -3.6208e-01, 1.1092e+01, -4.1122e+02, 6.968e+03, -7.2348e+04, 4.1046e+05, -9.9874e+05),
    5: (-4.3632, -3.0417e+00, 2.541e+01, -3.427e+02, 3.1205e+03, -1.8067e+04, 5.7379e+04, -7.7151e+04),
    6: (90.0, -3.2291e+00, 1.897e+01, -1.7589e+02, 1.1035e+03, -4.6013e+03, 1.1289e+04, -1.1553e+04),
    7: (-6.7059, -6.563e-01, -1.4319e+00, 5.3514e+00, -5.1623e+00, 3.4471e+00, 1.9622e+01, -4.3642e+01),
    8: (-90.0, 9.5232e-01, -6.5404e+00, 9.22e+00, 4.8478e+01, -1.8747e+02, 2.5119e+02, -1.2404e+02),
    9: (-5.1796, -2.2364e+00, 1.1115e+01, -4.2047e+01, 9.3292e+01, -1.016e+02, 3.7597e+01, 1.3189e+01),
    10: (-17.559, -9.6711e-01, 5.7235e-01, -1.9766e+00, 7.0676e+00, -1.0758e+01, 4.2714e+00, 2.3031e+00),
    11: (-3.9706, -9.2167e-01, 1.6666e+00, -2.7246e+00, 3.3649e+00, -2.8179e+00, 1.3576e+00, -2.7877e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335514B2/embodiment-7")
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
