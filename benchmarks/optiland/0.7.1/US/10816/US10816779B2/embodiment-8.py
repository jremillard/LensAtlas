"""US10816779B2/embodiment-8: miniature camera lens, 4 elements, 0.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-26.9092, 0.2, (1.62, 60.5)),  # 1
    (0.4463, 0.4664, None),
    (0.6548, 0.5624, (1.73, 29)),
    (5.0544, 0.2835, None),
    (INF, 0.03, None),  # 5: stop
    (INF, 0.2378, (1.73, 29)),
    (-5.4338, 0.058, None),
    (18.8162, 0.5665, (1.62, 60.5)),
    (-0.7395, 0.2193, None),
    (INF, 0.21, (1.52, 64.2)),  # 10
    (INF, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.6806, 4.8621e-02, -1.4552e-02, 2.9565e-03, -1.9591e-04),
    2: (-0.8691, -9.4738e-01, 8.2748e-01, -8.4635e-01, 2.7612e-01),
    3: (-0.9125, -2.8651e-01, -4.4019e-01, 3.253e-01, -4.6036e-02),
    4: (-8.4438, -2.2599e-01, 4.9887e-01, -7.5863e-01, 4.022e-01),
    7: (-0.0000000000000035038, -7.2952e-01, 1.3661e+01, -5.5998e+01, 6.9977e+01),
    8: (-5.0, -1.5177e+00, 8.4172e+00, -1.2896e+01, -5.3322e+00),
    9: (0.0939, 3.0609e-01, 2.7948e-01, -3.0901e+00, 7.924e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10816779B2/embodiment-8")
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
