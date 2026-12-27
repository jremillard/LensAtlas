"""US10564396B2/embodiment-2: wide-angle lens, 5 elements, 1.919 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 1.919 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (4.051, 0.295, (1.544, 56)),
    (0.976, 0.61, None),
    (INF, -0.033, None),  # 4: stop
    (2.688, 0.69, (1.544, 56)),  # 5
    (-0.982, 0.057, None),
    (3.112, 0.257, (1.661, 20.4)),
    (1.258, 0.126, None),
    (14.066, 0.796, (1.544, 56)),
    (-1.244, 0.607, None),  # 10
    (-8.523, 0.551, (1.661, 20.4)),
    (1.824, 0.296, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.21, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (9.9703, 2.454e-01, -2.7077e-01, 1.8769e-01, -1.406e-01, 5.8117e-02, -1.2442e-02),
    3: (0.45767, 4.7916e-01, 2.8308e-01, -8.6301e-01, 6.1313e+00, -1.8359e+01, 2.9925e+01),
    5: (0.43128, -4.3049e-02, 2.2749e-01, -2.8478e+00, 1.0406e+01, -2.077e+01, 1.4956e+01),
    6: (-2.5638, -2.5289e-01, 3.2966e-01, -1.4487e+00, 1.6093e+00, 4.0124e-01, -2.229e+00),
    7: (9.0561, -5.7674e-01, 1.2473e+00, -2.8957e+00, 3.8208e+00, -2.845e+00, 9.5889e-01),
    8: (-8.0197, -1.7138e-01, 4.9603e-01, -7.7091e-01, 6.6802e-01, -2.7433e-01, 2.9936e-02),
    9: (61.41, 9.0828e-02, -9.8237e-02, 3.2678e-01, -5.0485e-01, 3.8362e-01, -1.2785e-01),
    10: (-1.3128, 8.927e-03, 2.5339e-02, 1.9677e-02, -1.2408e-01, 1.6765e-01, -5.798e-02),
    11: (-111.38, -3.9216e-01, 2.0615e-01, -1.4561e-01, 1.6493e-02, -9.142e-03, 1.2639e-02),
    12: (-15.351, -1.4824e-01, 7.5186e-02, -3.166e-02, 6.075e-03, -2.84e-04, -3.3e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10564396B2/embodiment-2")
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
