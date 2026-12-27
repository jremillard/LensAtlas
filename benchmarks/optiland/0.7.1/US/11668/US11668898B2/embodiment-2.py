"""US11668898B2/embodiment-2: miniature camera lens, 5 elements, 3.05 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.05 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.233, None),  # 1: stop
    (0.941, 0.39, (1.534, 55.9)),
    (2.48, 0.165, None),
    (-24.919, 0.2, (1.658, 17.1)),
    (-18.267, 0.088, None),  # 5
    (INF, 0.137, None),
    (-2.85, 0.381, (1.705, 14)),
    (-10.335, 0.23, None),
    (5.436, 0.572, (1.529, 45.4)),
    (-3.768, 0.6, None),  # 10
    (-5.194, 0.29, (1.566, 37.4)),
    (2.439, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.131, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-9.5374, 1.4217e+00, -4.8449e+00, 1.826e+01, -4.6281e+01, 6.9354e+01, -4.4435e+01, 0.0, 0.0, 0.0),
    3: (0.0, -2.2431e-02, 5.4115e-01, -7.0169e+00, 4.7037e+01, -1.8082e+02, 3.661e+02, -3.0793e+02, 0.0, 0.0),
    4: (0.0, -1.6207e-01, 1.2996e+00, -1.3617e+01, 9.6477e+01, -3.6613e+02, 7.2313e+02, -5.8895e+02, 0.0, 0.0),
    5: (0.0, 8.8657e-02, -3.7061e+00, 6.67e+01, -6.2573e+02, 3.717e+03, -1.3858e+04, 3.1629e+04, -4.0404e+04, 2.2304e+04),
    7: (0.0, -3.4231e-01, -6.6258e-01, 1.7412e+01, -1.5387e+02, 7.941e+02, -2.4889e+03, 4.6494e+03, -4.7711e+03, 2.0869e+03),
    8: (0.0, -5.1605e-01, 1.5985e+00, -5.0478e+00, 1.3313e+01, -2.3683e+01, 2.8671e+01, -2.3803e+01, 1.2279e+01, -2.8984e+00),
    9: (0.0, -5.8712e-01, 1.2143e+00, -3.1194e+00, 5.7391e+00, -6.2709e+00, 4.0303e+00, -1.4766e+00, 2.7597e-01, -1.9189e-02),
    10: (3.0924, -2.145e-01, 2.0835e-01, -1.7632e-01, -1.4535e-01, 6.3794e-01, -6.9399e-01, 3.5921e-01, -9.1849e-02, 9.3385e-03),
    11: (0.0, -4.4066e-01, 1.5663e-01, 2.0867e-01, -2.37e-01, 1.1214e-01, -2.983e-02, 4.6304e-03, -3.9243e-04, 1.4065e-05),
    12: (-1.1451, -2.6681e-01, 9.3996e-02, 1.5227e-02, -2.9581e-02, 1.3392e-02, -3.2899e-03, 4.733e-04, -3.7319e-05, 1.2382e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-2")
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
