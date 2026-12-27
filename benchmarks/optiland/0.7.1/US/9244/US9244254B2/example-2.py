"""US9244254B2/example-2: miniature camera lens, 3 elements, 2.47 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.47 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.02, 0.42, (1.5438, 55.6)),  # 1: stop
    (1.96, 0.227, None),
    (51.688, 0.255, (1.5346, 56.1)),
    (-11.929, 0.418, None),
    (1.982, 0.913, (1.5346, 56.1)),  # 5
    (1.727, 0.12, None),
    (INF, 0.15, (1.5168, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.979e-03, 9.314e-01, -3.997e+00, -1.952e+01, 7.79e+01, 3.143e+02, -1.106e+03),
    2: (0.0, -2.583e-02, -5.949e-02, 3.212e+00, -1.09e+01, -2.567e+01, 1.293e+02, -1.255e+02),
    3: (0.0, -9.314e-01, 4.109e+00, -1.701e+01, 3.585e+01, -1.946e+01, 7.63e+00, -9.161e+01),
    4: (0.0, -1.045e+00, 3.075e+00, -7.237e+00, 1.033e+01, -2.013e+00, 2.068e+00, -3.957e+00),
    5: (0.0, -6.501e-01, 3.372e-01, -1.562e-01, -2.154e-01, 3.1e-01, 1.855e-02, -6.969e-02),
    6: (0.0, -2.523e-01, 1.929e-02, 3.111e-02, -1.193e-02, -7.721e-03, 5.284e-03, -8.925e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244254B2/example-2")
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
