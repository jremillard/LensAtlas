"""US11442256B2/embodiment-8: miniature camera lens, 4 elements, 4.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.55 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.254, None),  # 1: stop
    (1.321, 0.879, (1.544, 56)),
    (-4.802, 0.11, None),
    (-12.221, 0.23, (1.639, 23.5)),
    (1.998, 0.579, None),  # 5
    (INF, 0.885, None),
    (-5.612, 0.403, (1.669, 19.4)),
    (-2.349, 0.09, None),
    (-1.254, 0.28, (1.544, 56)),
    (-4.501, 0.3, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.5699, 1.3117e-01, -3.1214e-02, 5.2934e-02, -9.0815e-02, 9.7059e-02, -4.723e-02),
    3: (-35.008, 2.6422e-02, -4.6181e-04, -6.8374e-02, 4.4541e-02, -9.1953e-03, -4.1312e-03),
    4: (50.0, 2.4352e-02, 8.8743e-02, -2.595e-01, 2.587e-01, -3.7371e-02, -2.8482e-02),
    5: (-1.69, 6.398e-02, 5.2262e-03, 9.1701e-01, -3.2478e+00, 5.4642e+00, -3.0289e+00),
    7: (22.773, -2.2516e-01, 2.0426e-01, -2.7269e+00, 7.521e+00, -9.9472e+00, 5.1074e+00),
    8: (-0.80955, -3.0582e-01, 8.8705e-01, -3.6367e+00, 7.1225e+00, -6.9299e+00, 2.5955e+00),
    9: (0.27577, -3.0348e-01, 2.1746e+00, -5.5635e+00, 8.3036e+00, -6.7944e+00, 2.2318e+00),
    10: (6.0428, -2.354e-01, 8.2656e-01, -1.3438e+00, 1.119e+00, -5.0428e-01, 9.3509e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11442256B2/embodiment-8")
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
