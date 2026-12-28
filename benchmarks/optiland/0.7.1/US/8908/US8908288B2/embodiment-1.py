"""US8908288B2/embodiment-1: miniature camera lens, 5 elements, 1.57 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.57 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.325, 0.315, (1.634, 23.8)),  # 1
    (2.367, 0.305, None),
    (INF, -0.022, None),  # 3: stop
    (2.059, 0.375, (1.544, 55.9)),
    (-4.784, 0.094, None),  # 5
    (-5.088, 0.25, (1.634, 23.8)),
    (3.137, 0.062, None),
    (-2.801, 0.526, (1.544, 55.9)),
    (-0.418, 0.03, None),
    (1.374, 0.3, (1.535, 56.3)),  # 10
    (0.418, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.075, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.074, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.1449, 2.9567e-01, 2.4295e-01, -1.3594e+00, 3.521e+00, -2.9787e+00, 0.0, 0.0),
    2: (-90.0, 1.5115e+00, -6.2208e+00, 2.6253e+01, -5.417e+01, 3.576e+01, 0.0, 0.0),
    4: (-42.391, 4.6594e-01, -2.4755e+00, 1.0421e+00, -3.3384e+01, -6.7484e-08, 0.0, 0.0),
    5: (-5.5104, -1.5038e+00, -1.7287e+00, -2.4276e+00, 6.5333e+00, 1.0493e-06, -4.2245e-06, 0.0),
    6: (-6.1106, -2.6808e+00, 2.274e+00, -4.7266e+01, 2.7326e+02, -3.8695e+02, 6.7945e-07, 0.0),
    7: (0.76656, -9.8526e-01, 1.65e+00, -2.8593e+00, -1.3481e-01, 0.0, 0.0, 0.0),
    8: (15.0, 5.6554e-01, -4.4391e-01, 1.5722e+00, -1.274e+01, 4.3128e+01, -6.7678e+01, 4.0885e+01),
    9: (-3.4717, -1.5368e+00, 6.3198e+00, -2.4335e+01, 5.9223e+01, -6.1656e+01, 2.1204e+01, 0.0),
    10: (-3.9189, -3.0798e-01, -8.854e-01, 2.2164e+00, -2.4745e+00, 1.6981e+00, -6.6056e-01, 1.0817e-01),
    11: (-4.6381, -2.2036e-01, -2.5501e-01, 6.8398e-01, -8.2286e-01, 5.8512e-01, -2.298e-01, 3.7554e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908288B2/embodiment-1")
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
