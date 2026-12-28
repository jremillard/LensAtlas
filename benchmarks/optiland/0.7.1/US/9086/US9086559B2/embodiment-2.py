"""US9086559B2/embodiment-2: miniature camera lens, 5 elements, 2.63 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.63 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.562, 0.358, (1.544, 55.9)),  # 1
    (7.008, 0.031, None),
    (INF, 0.347, None),  # 3: stop
    (-14.616, 0.25, (1.607, 26.6)),
    (-7.01, 0.1, None),  # 5
    (-1.768, 0.51, (1.544, 55.9)),
    (-1.317, 0.1, None),
    (-1.253, 0.384, (1.64, 23.3)),
    (-1.012, 0.03, None),
    (1.341, 0.449, (1.64, 23.3)),  # 10
    (0.735, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.524, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.69181, -1.6747e-02, 4.804e-04, -2.7117e-01, -1.9596e-01, 5.1214e-01, -8.4253e-01, 0.0),
    2: (-90.0, -3.7358e-02, -5.2123e-01, 1.4076e+00, -4.5033e+00, 6.649e+00, -3.7835e+00, 0.0),
    4: (1.0, -3.7256e-01, 3.2932e-01, -3.4324e+00, 9.4175e+00, -1.4236e+01, 7.866e+00, 0.0),
    5: (1.0, -2.3815e-01, 3.3496e-01, -1.0956e+00, 1.4565e+00, -1.3777e+00, 5.3086e-01, 0.0),
    6: (-9.0851, -1.2601e-01, 1.9287e-01, 6.0238e-02, -4.1473e-01, 2.7612e-01, -6.4012e-02, 0.0),
    7: (-2.3512, -4.993e-01, 9.8813e-01, -1.0621e+00, 4.9817e-01, -9.3101e-03, 0.0, 0.0),
    8: (-1.0, -3.6016e-01, 1.2122e+00, -1.7756e+00, 1.4612e+00, -7.5702e-01, 2.973e-01, -1.0205e-01),
    9: (-6.0064, -3.7137e-01, 6.6716e-01, -7.7579e-01, 6.0104e-01, -2.6965e-01, 5.8896e-02, -4.474e-03),
    10: (-2.9262, -2.5487e-01, 7.0389e-02, -1.0571e-02, 3.3418e-03, -7.0191e-04, 1.2247e-04, -2.5039e-05),
    11: (-3.6894, -1.3648e-01, 4.5132e-02, -1.0792e-02, 1.2169e-03, -8.9984e-07, -1.4829e-05, 1.7214e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9086559B2/embodiment-2")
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
