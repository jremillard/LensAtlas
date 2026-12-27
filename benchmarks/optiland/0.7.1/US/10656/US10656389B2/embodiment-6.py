"""US10656389B2/embodiment-6: miniature camera lens, 5 elements, 1.3 mm, f/1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.3 / 1.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 0.335, (1.544, 55.9)),  # 1
    (34.344, 0.361, None),
    (INF, 0.016, None),  # 3: stop
    (INF, 0.417, (1.544, 55.9)),
    (-0.751, 0.099, None),  # 5
    (-4.866, 0.15, (1.639, 23.5)),
    (1.37, 0.061, None),
    (-2.699, 0.585, (1.544, 55.9)),
    (-0.444, 0.03, None),
    (0.899, 0.28, (1.535, 55.7)),  # 10
    (0.37, 0.375, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.157, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (90.0, 4.6869e-01, -1.9587e-01, 3.2742e-02, 6.5576e-01, -7.2844e-01, 4.7604e-01, 6.1341e-02),
    2: (90.0, 8.0467e-01, 1.7901e+00, -2.5002e+01, 1.6504e+02, -5.7996e+02, 1.1454e+03, -9.6765e+02),
    4: (0.0, -5.8417e-01, 1.0316e+01, -4.0444e+02, 6.9581e+03, -7.2348e+04, 4.1046e+05, -9.9874e+05),
    5: (-9.9889, -4.0103e+00, 3.1196e+01, -3.6261e+02, 3.1841e+03, -1.8123e+04, 5.7379e+04, -7.7151e+04),
    6: (49.857, -3.8282e+00, 1.8707e+01, -1.6227e+02, 1.1808e+03, -4.8865e+03, 1.1289e+04, -1.1553e+04),
    7: (-26.033, -4.3242e-01, -1.8042e+00, 5.2563e+00, -2.9098e+00, -1.4528e+00, -3.1305e+00, -2.0845e+00),
    8: (-4.6288, 2.0056e+00, -8.6827e+00, 9.2005e+00, 4.9669e+01, -1.8589e+02, 2.4951e+02, -1.2891e+02),
    9: (-4.3003, -2.3338e+00, 1.1573e+01, -4.2736e+01, 9.51e+01, -9.7851e+01, 3.6333e+01, -1.0284e+00),
    10: (-7.7172, -6.668e-01, 7.1073e-01, -2.2707e+00, 6.3425e+00, -9.0693e+00, 6.704e+00, -2.021e+00),
    11: (-3.7246, -6.671e-01, 1.208e+00, -2.3135e+00, 3.2917e+00, -2.8946e+00, 1.3817e+00, -2.7238e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656389B2/embodiment-6")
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
