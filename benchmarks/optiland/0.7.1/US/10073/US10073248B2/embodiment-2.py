"""US10073248B2/embodiment-2: wide-angle lens, 6 elements, 2 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.147, 0.661, (1.544, 56)),  # 1
    (2.363, 0.268, None),
    (4.36, 0.22, (1.66, 20.4)),
    (3.746, 0.046, None),
    (INF, 0.043, None),  # 5: stop
    (11.795, 0.501, (1.535, 55.8)),
    (-1.349, 0.191, None),
    (2.944, 1.028, (1.515, 56.5)),
    (-0.871, 0.101, None),
    (-0.589, 0.28, (1.66, 20.4)),  # 10
    (-1.136, 0.447, None),
    (1.144, 0.32, (1.544, 56)),
    (0.763, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.216, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (28.218, 1.9089e-01, -1.1728e-01, 7.8314e-02, -3.3187e-02, 8.3022e-03, -6.9844e-04, 0.0),
    2: (-22.722, 7.8168e-01, -1.2397e+00, 9.2851e+00, -4.1249e+01, 1.032e+02, -1.0466e+02, 0.0),
    3: (-7.0644, -3.5301e-02, -4.4748e-01, -2.5981e-01, -2.8863e+00, 0.0, 0.0, 0.0),
    4: (-74.832, 1.749e-01, -4.5047e-01, -1.7978e+00, 1.7464e+01, -3.9514e+01, 0.0, 0.0),
    6: (-81.432, -8.552e-02, 6.2579e-01, -5.5398e+00, 3.0866e+01, -6.7689e+01, 5.3748e+01, 0.0),
    7: (1.4757, -3.6828e-01, 4.3016e-01, -2.4298e-01, -4.5643e-01, 1.2199e+00, 2.4356e+00, 0.0),
    8: (-40.051, -1.2875e-01, 7.6883e-02, 1.054e-01, -4.8941e-01, 7.5557e-01, -3.5646e-01, 0.0),
    9: (-0.54855, 7.5853e-01, -2.9715e+00, 6.6208e+00, -7.8811e+00, 4.6938e+00, -1.0551e+00, 0.0),
    10: (-1.4353, 1.0442e+00, -4.5569e+00, 1.103e+01, -1.4591e+01, 1.0523e+01, -3.8935e+00, 5.8532e-01),
    11: (-0.96885, 3.4811e-01, -6.8802e-01, 1.1932e+00, -9.3139e-01, 3.2218e-01, -3.4165e-02, -2.9306e-03),
    12: (-1.7358, -7.2158e-01, 4.3579e-01, -4.9462e-01, 5.635e-01, -3.2377e-01, 8.9925e-02, -9.9447e-03),
    13: (-1.6957, -5.4693e-01, 4.597e-01, -2.6785e-01, 1.0582e-01, -2.6666e-02, 3.8329e-03, -2.3834e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073248B2/embodiment-2")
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
