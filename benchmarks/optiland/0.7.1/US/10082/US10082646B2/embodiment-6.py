"""US10082646B2/embodiment-6: wide-angle lens, 6 elements, 2.74 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.74 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.048, None),  # 1: stop
    (2.326, 0.324, (1.559, 40.4)),
    (6.312, 0.1, None),
    (-6.095, 0.436, (1.544, 56)),
    (-1.639, 0.03, None),  # 5
    (2.993, 0.24, (1.671, 19.5)),
    (1.762, 0.357, None),
    (-1.385, 0.398, (1.584, 28.2)),
    (-12.806, 0.03, None),
    (2.262, 0.89, (1.544, 56)),  # 10
    (-0.599, 0.03, None),
    (14.37, 0.35, (1.559, 40.4)),
    (0.604, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.289, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (9.2769, -1.4584e-01, -5.2796e-01, 6.4427e-01, -9.6969e-01, -2.0668e+00, 1.1443e+00, 0.0),
    3: (-1.1474, -8.598e-02, -3.2092e-01, -6.9457e-01, 4.621e-01, 4.175e-01, 1.0412e-01, 0.0),
    4: (-20.96, 1.2983e-01, -3.6262e-01, 4.5894e-01, -2.8415e+00, 4.8672e+00, 1.7959e-01, -3.0418e+00),
    5: (-1.5429, 7.4582e-02, -1.9666e-01, 1.0092e-01, 9.3734e-01, -2.3539e+00, 2.2692e+00, -9.9686e-01),
    6: (-76.61, 5.5174e-02, -1.3726e+00, 3.1317e+00, -4.8551e+00, 4.0521e+00, -1.6015e+00, 1.4578e-01),
    7: (-13.904, 4.7413e-02, -4.8618e-01, 9.2749e-01, -1.0499e+00, 7.3512e-01, -2.9942e-01, 5.2467e-02),
    8: (-5.6464, 1.1826e-01, -5.5031e-01, 1.1563e+00, -9.2846e-01, 2.1688e-01, 8.1177e-02, -3.6558e-02),
    9: (83.777, -2.6741e-01, 7.0317e-01, -1.5574e+00, 1.889e+00, -1.3597e+00, 5.4207e-01, -8.8641e-02),
    10: (-89.995, -9.7092e-02, 1.8932e-01, -1.8677e-01, 1.0657e-01, -3.4047e-02, 4.8237e-03, -1.5094e-04),
    11: (-3.6289, -1.4285e-01, 2.9742e-02, 1.8762e-01, -1.5501e-01, 5.2001e-02, -8.2142e-03, 5.0452e-04),
    12: (-6.8727, -1.1134e-01, 4.0244e-02, -2.545e-02, 1.42e-02, -4.1124e-03, 5.9152e-04, -3.4169e-05),
    13: (-5.2264, -8.3325e-02, 2.7389e-02, -5.6426e-03, 4.8561e-04, 3.293e-05, -1.0566e-05, 6.2438e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10082646B2/embodiment-6")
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
