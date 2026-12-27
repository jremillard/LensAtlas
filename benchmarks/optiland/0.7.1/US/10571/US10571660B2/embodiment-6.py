"""US10571660B2/embodiment-6: wide-angle lens, 5 elements, 2.24 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.24 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.644, 0.389, (1.544, 55.9)),
    (INF, 0.206, None),
    (-4.111, 0.516, (1.511, 56.8)),
    (-1.476, 0.165, None),  # 5
    (-0.546, 0.339, (1.669, 19.5)),
    (-0.667, 0.03, None),
    (1.369, 0.2, (1.669, 19.5)),
    (0.606, 0.03, None),
    (0.597, 0.493, (1.544, 55.9)),  # 10
    (1.194, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.6445, -1.8976e-01, 3.9351e-01, 1.774e+00, -4.8008e+01, 2.256e+02, -4.1933e+02, 2.256e+02),
    3: (0.0, -2.3426e-01, -5.6776e-01, -4.663e+00, 5.027e+01, -2.417e+02, 5.2919e+02, -4.4689e+02),
    4: (-39.67, -6.1748e-01, 1.3706e+00, -1.9664e+01, 1.1003e+02, -3.7929e+02, 6.9021e+02, -5.0075e+02),
    5: (-15.776, -1.412e+00, 3.1408e+00, -8.7572e+00, 1.4966e+01, -1.2781e+01, 5.1882e+00, -8.0166e-01),
    6: (-2.3584, -1.8104e+00, 6.6705e+00, -1.5633e+01, 2.1969e+01, -1.5686e+01, 5.1344e+00, -6.0533e-01),
    7: (-1.7053, -4.878e-01, 1.639e+00, -3.0115e+00, 4.1132e+00, -4.4031e+00, 3.0896e+00, -8.5153e-01),
    8: (-2.6152, -3.1367e-01, 3.8325e-02, 3.1383e-01, -8.3631e-01, 8.3181e-01, -3.5389e-01, 5.1955e-02),
    9: (-3.6124, -4.5464e-01, 5.9928e-01, -6.94e-01, 4.9198e-01, -1.9378e-01, 3.8947e-02, -3.1018e-03),
    10: (-4.0746, -2.9623e-01, 2.8802e-01, -2.1759e-01, 1.2059e-01, -4.5065e-02, 9.2958e-03, -7.6502e-04),
    11: (-7.2224, -5.5188e-02, 3.716e-03, 1.4945e-02, -1.2564e-02, 4.2009e-03, -7.0667e-04, 4.7235e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571660B2/embodiment-6")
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
