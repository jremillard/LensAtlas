"""US11828910B2/embodiment-4: wide-angle lens, 5 elements, 2.86 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.048, None),  # 1: stop
    (2.106, 0.76, (1.545, 56.1)),
    (-11.344, 0.083, None),
    (INF, 0.172, None),
    (79.915, 0.223, (1.686, 18.4)),  # 5
    (7.508, 0.247, None),
    (-2.396, 0.359, (1.566, 37.4)),
    (27.386, 0.065, None),
    (1.645, 0.573, (1.544, 56)),
    (-1.149, 0.125, None),  # 10
    (2.627, 0.343, (1.545, 56.1)),
    (0.628, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.296, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-15.212, 1.0098e-01, 4.896e-01, -5.8824e+00, 2.5104e+01, -5.1601e+01, 4.1012e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.0446e-01, -2.0757e-01, 7.1971e-01, -1.6664e+00, 2.9135e+00, -1.9463e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.8495e-01, -3.4129e-02, -1.2963e+00, 5.8425e+00, -6.6527e+00, 2.3856e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (12.871, -5.4557e-02, -5.953e-01, 1.3483e+00, -1.5886e+00, 1.8517e+00, -1.4762e+00, 4.741e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.59112, 3.5273e-01, -7.3115e-01, 1.0695e+00, -9.9378e-01, 1.8938e-01, 4.4552e-01, -2.5364e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (99.0, -1.7217e-01, -7.2426e-01, 1.4214e+00, -9.0631e-01, -1.5587e-01, 4.3324e-01, -1.3431e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, 4.2025e-02, -5.3101e-01, 6.4749e-01, 8.0997e-02, -1.24e+00, 1.677e+00, -1.1884e+00, 5.0801e-01, -1.317e-01, 1.9121e-02, -1.1955e-03, 0.0, 0.0),
    10: (-1.0, 1.1791e+00, -2.9388e+00, 5.9131e+00, -8.0977e+00, 7.3727e+00, -4.5726e+00, 1.9748e+00, -5.9837e-01, 1.2558e-01, -1.7478e-02, 1.4557e-03, -5.498e-05, 6.5444e-06),
    11: (0.0549, 7.1884e-02, -3.0697e+00, 8.7294e+00, -1.3238e+01, 1.2693e+01, -8.1961e+00, 3.6814e+00, -1.1666e+00, 2.6032e-01, -4.0083e-02, 4.0578e-03, -2.4323e-04, 0.0),
    12: (-1.0, -1.3436e+00, 1.8301e+00, -1.8831e+00, 1.4433e+00, -8.4146e-01, 3.7732e-01, -1.2949e-01, 3.3422e-02, -6.3192e-03, 8.4276e-04, -7.4674e-05, 3.9302e-06, -9.2726e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828910B2/embodiment-4")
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
