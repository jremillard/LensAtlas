"""US8411377B2/table-4: miniature camera lens, 4 elements, 2.15 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.15 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.44214, 0.307, (1.53, 55.8)),  # 1
    (17.6362, 0.02, None),
    (INF, 0.092, None),  # 3: stop
    (2.28079, 0.275, (1.544, 55.9)),
    (4.1124, 0.428, None),  # 5
    (-1.18956, 0.582, (1.544, 55.9)),
    (-0.45439, 0.05, None),
    (1.2858, 0.25, (1.634, 23.8)),
    (0.44563, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-9.87207, -1.05801e-01, -7.80079e-01, 3.75463e+00, -1.79611e+01, 2.98714e+01, -2.25255e+01),
    2: (0.0, -7.13653e-01, 1.00465e+00, -1.55168e+01, 6.97215e+01, -9.48085e+01, -5.08204e+01),
    4: (-1.0, -4.84988e-01, -1.3814e+00, 3.20408e+00, -1.93736e+01, 1.41313e+02, -3.61806e+02),
    5: (2.84036, -9.5933e-03, -9.70648e-01, 8.58235e-01, 1.97321e+00, -1.44593e+01, 1.82618e+01),
    6: (-9.9281, -7.13659e-01, 3.28742e+00, -1.75298e+01, 5.16226e+01, -7.44402e+01, 4.22143e+01),
    7: (-3.7587, -8.44327e-01, 1.88249e+00, -3.95821e+00, 4.10432e+00, -1.21748e+00, 1.81894e-02),
    8: (-0.216417, -5.68142e-01, 4.04659e-01, -2.59138e-01, -3.76484e-02, 1.75635e-01, -8.24129e-02),
    9: (-4.98165, -1.88842e-01, 1.29427e-01, -1.03299e-01, 5.31076e-02, -1.36275e-02, 5.31458e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8411377B2/table-4")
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
