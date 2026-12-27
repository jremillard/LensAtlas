"""US9638893B2/embodiment-3: miniature camera lens, 3 elements, 1.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 1.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (1.691109329, 0.846, (1.535, 56.07)),
    (-1.132731845, 0.278, None),
    (-0.391595003, 0.311, (1.642, 22.46)),
    (-0.641741143, 0.03, None),  # 5
    (1.406984957, 0.815, (1.535, 56.07)),
    (1.553255062, 0.252, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.318, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-19.49115, 2.503769e-01, -1.68246e-01, -5.745426e+00, 1.711465e+01, 2.558724e+01, -3.979505e+02, 9.232178e+02),
    3: (-2.320148, -5.273542e-01, 9.285361e-01, -7.68935e+00, 2.19966e+01, 1.216111e+01, -1.451439e+02, 1.634916e+02),
    4: (-0.7413095, 1.655925e+00, -1.468505e+00, 7.090514e+00, 5.324183e+00, -5.05023e+01, 5.272043e+01, 1.465224e+01),
    5: (-0.916754, 4.218113e-01, -3.857547e-01, 2.868973e+00, -2.28924e+00, -1.590342e+00, -9.558163e-01, 3.506766e+00),
    6: (-0.2841731, -6.113581e-01, 3.316423e-01, 1.295575e-01, -3.944963e-01, -1.036998e+00, 2.5537e+00, -1.540374e+00),
    7: (-5.961438, -1.13155e-01, 4.313548e-02, -2.339485e-02, -1.799633e-03, 8.737996e-03, -4.23308e-03, 5.775537e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638893B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
