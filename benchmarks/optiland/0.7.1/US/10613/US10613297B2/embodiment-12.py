"""US10613297B2/embodiment-12: miniature camera lens, 6 elements, 3.98 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.98 / 1.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.39, None),  # 1: stop
    (1.678, 0.698, (1.545, 56.1)),
    (9.08, 0.07, None),
    (13.36, 0.23, (1.66, 20.4)),
    (4.268, 0.189, None),  # 5
    (INF, 0.182, None),
    (17.997, 0.487, (1.66, 20.4)),
    (39.139, 0.247, None),
    (-2.985, 0.622, (1.544, 56)),
    (-1.462, 0.04, None),  # 10
    (2.728, 0.34, (1.66, 20.4)),
    (1.971, 0.521, None),
    (3.184, 0.35, (1.511, 56.8)),
    (1.402, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.51, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11929, -8.1933e-03, 1.3222e-02, -4.0956e-02, 3.8576e-02, -1.8634e-02, -1.5629e-03, 0.0),
    3: (-94.727, -1.0336e-01, 1.2461e-01, 1.8111e-03, -1.5828e-01, 1.2311e-01, -3.124e-02, 0.0),
    4: (-99.0, -1.6063e-01, 3.2697e-01, -1.7072e-01, -9.3184e-02, 1.5156e-01, -4.4827e-02, 0.0),
    5: (-15.689, -6.8406e-02, 2.4706e-01, -2.5563e-01, 2.1133e-01, -1.4691e-01, 7.08e-02, 0.0),
    7: (-44.747, -1.6044e-01, 1.2792e-01, -5.1425e-01, 9.8225e-01, -1.1282e+00, 6.6253e-01, -1.401e-01),
    8: (-99.0, -1.0498e-01, 6.5582e-02, -1.2241e-01, 1.2927e-01, -8.3758e-02, 3.0649e-02, -3.2528e-03),
    9: (-6.2725, -1.7817e-02, 7.3036e-02, -4.5582e-02, 2.0941e-02, -5.5919e-03, 5.1351e-04, 0.0),
    10: (-1.5286, -1.1705e-02, 4.4642e-02, -3.8735e-02, 3.7107e-02, -1.5035e-02, 2.3061e-03, -8.9059e-05),
    11: (0.013668, -1.3062e-01, 3.8617e-02, -1.8471e-02, 3.7801e-03, -8.1126e-04, 1.6766e-04, 0.0),
    12: (-1.6078, -1.5095e-01, 6.5293e-02, -2.6317e-02, 6.5902e-03, -9.2379e-04, 7.0135e-05, -2.5032e-06),
    13: (-35.359, -2.3132e-01, 8.355e-02, -1.4417e-02, 2.158e-03, -3.8381e-04, 4.6868e-05, -2.3118e-06),
    14: (-7.0632, -1.4465e-01, 6.4228e-02, -2.2142e-02, 5.43e-03, -8.5e-04, 7.4693e-05, -2.7523e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10613297B2/embodiment-12")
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
