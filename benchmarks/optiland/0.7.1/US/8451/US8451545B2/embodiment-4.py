"""US8451545B2/embodiment-4: miniature camera lens, 5 elements, 4.23 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.23 / 3.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.115, None),  # 1: stop
    (1.692563, 0.526, (1.535, 56.3)),
    (11.121373, 0.103, None),
    (3.034228, 0.262, (1.633, 23.4)),
    (1.708375, 0.504, None),  # 5
    (-175.07868, 0.412, (1.535, 56.3)),
    (-7.417758, 0.69, None),
    (50.0, 0.96, (1.535, 56.3)),
    (-0.924454, 0.212, None),
    (-0.967772, 0.431, (1.535, 56.3)),  # 10
    (3.220075, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.362, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.864088, -1.28569e-02, -1.33309e-03, 3.63338e-02, -8.91984e-02, 7.33844e-02, 6.3708e-03),
    3: (-45.8599, -5.77372e-02, 1.14838e-01, 8.52022e-02, -2.02564e-01, -4.35565e-01, 8.27201e-01),
    4: (-0.033865, -2.09549e-01, 3.01719e-01, -1.76475e-01, -3.33498e-01, 4.48465e-01, -2.39055e-02),
    5: (1.98002, -2.03117e-01, 2.05725e-01, -2.47215e-01, 7.3391e-02, -2.21802e-02, 1.44922e-02),
    6: (50.0, -7.59005e-02, 5.85643e-03, 5.54235e-02, -3.25023e-02, 1.99915e-02, -4.66865e-03),
    7: (5.93129, -8.54209e-02, 1.70799e-02, -7.2299e-03, 1.20566e-02, 4.15047e-04, -5.4599e-05),
    8: (45.7617, -9.00664e-02, 2.2819e-02, -1.62626e-02, 1.63212e-03, 1.14987e-03, -2.26131e-04),
    9: (-3.64824, -8.16794e-02, 3.27492e-02, -1.20968e-02, 8.62941e-04, 5.01526e-04, -2.03652e-05),
    10: (-5.04303, -3.60234e-02, 3.16828e-03, 1.71655e-03, -2.13999e-04, 8.83016e-06, -1.57191e-06),
    11: (-0.180045, -5.14646e-02, 5.91053e-03, -7.72595e-04, 2.83937e-05, 4.63551e-06, -4.80753e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8451545B2/embodiment-4")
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
