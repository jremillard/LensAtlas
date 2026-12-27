"""US10353176B2/embodiment-2: wide-angle lens, 6 elements, 1.82 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.82 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.051, None),  # 1: stop
    (-73.624, 0.233, (1.544, 55.9)),
    (14.289, 0.04, None),
    (1.969, 0.289, (1.544, 55.9)),
    (3.691, 0.041, None),  # 5
    (1.703, 0.205, (1.66, 20.4)),
    (1.904, 0.193, None),
    (-8.503, 0.895, (1.544, 55.9)),
    (-0.72, 0.035, None),
    (11.484, 0.2, (1.66, 20.4)),  # 10
    (1.299, 0.073, None),
    (0.545, 0.317, (1.544, 55.9)),
    (0.472, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.246, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0000000038204, -3.5976e-01, 4.9508e-02, -1.7741e+00, -6.8961e+00, 0.0, 0.0, 0.0),
    3: (-8.3535, -1.2902e+00, 2.6092e-01, -3.3705e+00, 4.1787e+00, 0.0, 0.0, 0.0),
    4: (-32.725, -1.2274e-01, -3.117e+00, 8.9051e+00, -3.2953e+01, 4.4392e+01, 0.0, 0.0),
    5: (-8.6693, -3.437e-01, 3.8982e-01, -2.2767e+00, 2.9747e+00, -1.8582e+00, 0.0, 0.0),
    6: (-90.0, 1.9379e-01, -6.3712e+00, 2.2105e+01, -3.4783e+01, 2.6996e+01, -8.5154e+00, 6.2275e-03),
    7: (-16.308, -2.5135e-01, -7.3921e-01, 2.343e+00, -2.3465e+00, 9.7004e-01, -1.5722e-01, 0.0),
    8: (-13.538, -5.3833e-02, 3.6343e-01, -4.8555e-01, 3.4115e-01, -1.1287e-01, 1.0454e-02, 0.0),
    9: (-2.1731, -3.5055e-01, 7.0894e-01, -1.2485e+00, 1.4294e+00, -8.2115e-01, 2.2532e-01, -2.3893e-02),
    10: (-1.0, 8.6096e-02, 3.7309e-02, -2.1282e-01, 1.9002e-01, -8.2483e-02, 1.7398e-02, -1.4024e-03),
    11: (-25.576, 3.3247e-01, -4.0733e-01, 2.4803e-01, -9.2143e-02, 2.0437e-02, -2.4296e-03, 1.1688e-04),
    12: (-4.4458, 2.8642e-02, -1.3831e-01, 6.6043e-02, -1.173e-02, 5.1829e-04, 7.2059e-05, -6.3265e-06),
    13: (-2.9594, -8.6949e-02, -4.7564e-04, 8.4105e-03, -4.0905e-03, 1.076e-03, -1.4038e-04, 6.8346e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10353176B2/embodiment-2")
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
