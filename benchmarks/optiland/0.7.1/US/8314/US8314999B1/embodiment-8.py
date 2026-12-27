"""US8314999B1/embodiment-8: miniature camera lens, 4 elements, 3.15 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.15 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.094, None),  # 1: stop
    (1.50685, 0.546, (1.544, 55.9)),
    (-6.2433, 0.283, None),
    (-1.26977, 0.403, (1.632, 23.4)),
    (-2.27177, 0.423, None),  # 5
    (2.27956, 0.383, (1.53, 55.8)),
    (1.37654, 0.222, None),
    (0.92552, 0.484, (1.53, 55.8)),
    (1.0157, 0.5, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.74097, 1.63486e-01, -2.63529e-01, -1.5821e-02, -6.60114e-01, -2.66765e-03, 0.0),
    3: (-3.44368, -2.38109e-01, -2.25746e-01, -1.01533e-01, 1.5562e-01, -4.6703e-02, 0.0),
    4: (1.23193, -5.86586e-02, 6.01551e-01, -4.68451e-01, 1.02049e+00, 3.60005e-02, 0.0),
    5: (3.2973, 2.21127e-02, 3.24375e-01, 4.49278e-02, -1.43599e-04, 5.60826e-02, 0.0),
    6: (-0.680626, -1.52583e-01, 2.74188e-02, -1.14433e-02, 1.31846e-04, -7.59174e-03, -1.09404e-03),
    7: (-12.879, -4.30888e-02, -5.92926e-03, 4.68481e-03, -8.33727e-03, 2.73149e-03, -3.8367e-04),
    8: (-1.24159, -6.48643e-01, 5.6262e-01, -3.54887e-01, 1.21486e-01, -1.96761e-02, 1.20104e-03),
    9: (-2.29578, -3.39293e-01, 2.4556e-01, -1.20469e-01, 3.02042e-02, -3.82089e-03, 2.24082e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8314999B1/embodiment-8")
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
