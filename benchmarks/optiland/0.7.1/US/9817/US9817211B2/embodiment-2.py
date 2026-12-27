"""US9817211B2/embodiment-2: miniature camera lens, 4 elements, 1.989 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 1.989 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (INF, 0.0, None),  # 2: stop
    (2.47, 0.529, (1.535, 56)),
    (-1.758, 0.244, None),
    (-0.995, 0.245, (1.634, 23.9)),  # 5
    (-1.986, 0.082, None),
    (-1.526, 0.53, (1.535, 56)),
    (-0.76, 0.03, None),
    (1.137, 0.474, (1.634, 23.9)),
    (0.686, 0.796, None),  # 10
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.061, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-22.925, -3.06e-03, -5.8881e-01, -1.2657e-01, -6.7867e+00, 3.6137e+01, -7.8194e+01),
    4: (3.1307, -4.4e-01, 4.7018e-01, -3.1337e+00, 9.9512e+00, -1.523e+01, 6.6926e+00),
    5: (-0.41132, -8.835e-01, 1.1033e+00, 2.5711e+00, -7.6703e+00, 9.3442e+00, -3.1733e+00),
    6: (2.062, -4.595e-02, 1.1127e-02, 1.7646e-02, -2.291e-02, -1.317e-02, 3.0368e-01),
    7: (-2.1297, 1.0452e+00, -2.8541e+00, 4.9397e+00, -6.4412e+00, 5.4974e+00, -1.9679e+00),
    8: (-2.1956, 5.7103e-02, -5.064e-01, 1.8558e+00, -3.4158e+00, 3.1666e+00, -1.0665e+00),
    9: (-0.99468, -4.9041e-01, 1.1823e-01, 1.6698e-01, -3.6301e-01, 3.0289e-01, -1.0536e-01),
    10: (-3.6855, -1.9635e-01, 9.7398e-02, -3.959e-02, 1.106e-02, -2.9e-03, 3.95e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9817211B2/embodiment-2")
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
