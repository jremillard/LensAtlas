"""US8432619B2/embodiment-8: miniature camera lens, 6 elements, 5.19 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.19 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.1389, 1.387, (1.53, 55.8)),  # 1
    (7.6923, 0.11, None),
    (1.54916, 0.29, (1.607, 26.6)),
    (0.93815, 0.537, None),
    (INF, 0.03, None),  # 5: stop
    (3.8704, 1.012, (1.544, 55.9)),
    (-1.82007, 0.446, None),
    (2.84161, 0.41, (1.614, 25.6)),
    (1.82763, 0.385, None),
    (-11.607, 0.469, (1.544, 55.9)),  # 10
    (-26.0324, 0.475, None),
    (-3.3393, 0.8, (1.535, 56.3)),
    (-82.346, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.306, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.201627, -1.4782e-02, -3.00634e-03, -6.8105e-04, 2.58515e-04, -1.30588e-05, 3.89694e-07, 0.0),
    2: (-1.60589, -4.13255e-02, 8.50792e-03, -1.89317e-03, 6.85204e-04, 0.0, 0.0, 0.0),
    3: (0.0608136, -1.16386e-01, 4.30151e-02, -8.66876e-03, 3.21226e-03, 0.0, 0.0, 0.0),
    4: (0.0271227, -1.84635e-01, 9.86011e-02, -2.20227e-01, 2.59529e-01, 0.0, 0.0, 0.0),
    6: (6.88666, -5.39e-02, -3.58016e-02, 4.53456e-02, -4.60229e-02, -1.32863e-02, 0.0, 0.0),
    7: (0.156433, -1.38086e-01, 6.64627e-02, -5.0886e-02, 6.53913e-03, 0.0, 0.0, 0.0),
    8: (-1.69825, -2.68907e-01, 6.39777e-02, -8.85537e-02, 9.59904e-02, -5.2562e-02, 1.33136e-02, 0.0),
    9: (0.024846, -1.84557e-01, 1.58526e-02, 3.37702e-02, -3.23282e-02, 1.39418e-02, -2.35732e-03, 0.0),
    10: (-3.15902, -1.21306e-02, -1.58836e-02, 5.53684e-03, 2.42608e-03, 1.09416e-03, -9.76233e-04, 1.3198e-04),
    11: (93.6317, 3.35084e-03, -3.03184e-02, 7.73372e-03, -2.49323e-04, 1.89101e-05, 0.0, 0.0),
    12: (-0.234846, 6.23188e-02, -9.728e-04, -5.65763e-03, 1.84885e-03, -2.24846e-04, 0.0, 0.0),
    13: (0.0, -1.01425e-01, 1.49459e-02, 6.8069e-03, -2.3847e-03, 2.41515e-04, -8.91324e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432619B2/embodiment-8")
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
