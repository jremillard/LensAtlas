"""US8724235B2/embodiment-7: miniature camera lens, 3 elements, 1.99 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.99 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.417, 0.482, (1.544, 55.9)),  # 1
    (-0.93694, -0.087, None),
    (INF, 0.507, None),  # 3: stop
    (-0.50968, 0.266, (1.65, 21.4)),
    (-0.7359, 0.198, None),  # 5
    (1.39932, 0.554, (1.535, 56.3)),
    (1.13143, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-50.0, -5.56938e-01, -1.79405e+00, 4.28188e+00, -2.09655e+01, 2.02833e+01, -1.3319e+02, 3.62824e+01),
    2: (-1.96881, -7.15717e-01, 5.05666e-01, -3.40098e+00, 6.67002e+00, -4.31657e-03, -1.46201e-02, -1.2963e-02),
    4: (-3.84047, -1.30584e+00, 6.71079e+00, 2.67933e+01, -1.70201e+02, 2.33924e+02, -4.51868e-03, -7.38444e-02),
    5: (-2.21835, -3.53436e-02, -3.57928e-02, 9.32129e+00, 2.50918e+01, -1.74577e+02, 2.4234e+02, -7.57803e+01),
    6: (-3.7241, -9.51276e-01, 1.06039e+00, -7.55228e-01, 5.54147e-01, -7.41607e-02, -3.09409e-01, -6.56022e-01),
    7: (-3.03751, -5.29213e-01, 4.86785e-01, -2.74492e-01, 2.1823e-02, 3.34304e-02, 7.54967e-03, -1.55608e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724235B2/embodiment-7")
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
