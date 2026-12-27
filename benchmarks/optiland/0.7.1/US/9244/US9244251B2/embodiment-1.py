"""US9244251B2/embodiment-1: miniature camera lens, 4 elements, 1.47 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.47 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.232, 0.42, (1.531, 55.8)),  # 1
    (-4.523, 0.39, None),
    (INF, 0.11, None),  # 3: stop
    (-3.864, 0.52, (1.531, 55.8)),
    (-0.993, 0.09, None),  # 5
    (-1.381, 0.69, (1.531, 55.8)),
    (-0.594, 0.03, None),
    (1.158, 0.3, (1.6375, 23)),
    (0.559, 0.25, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.62, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.85656e-01, -3.89214e-01, 3.15686e-01, -1.17287e-01, -4.73153e-04, 1.06043e-02),
    2: (0.0, 6.79828e-01, -1.56009e+00, 3.15566e+00, -4.01509e+00, 2.81505e+00, -7.92998e-01),
    4: (0.0, -3.64682e-01, -3.44106e+00, 2.876e+01, -6.23894e+01, -1.45861e+01, -2.68636e+00),
    5: (0.0, 3.06079e-01, 5.68396e-01, -4.92761e+00, 6.71872e+00, 0.0, 0.0),
    6: (0.0, 7.89712e-01, -4.45671e-01, 1.79649e-01, 8.69763e-03, 0.0, 0.0),
    7: (-0.8997, 8.77006e-01, -2.27001e+00, 3.45943e+00, -1.74291e-01, -2.9265e+00, 1.61054e+00),
    8: (0.0, -6.68796e-01, -2.33125e-01, 6.38352e-01, -3.76125e-01, 0.0, 0.0),
    9: (-3.6548, -2.8169e-01, 4.44769e-02, 1.39017e-01, -1.44531e-01, 5.6054e-02, -8.54572e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244251B2/embodiment-1")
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
