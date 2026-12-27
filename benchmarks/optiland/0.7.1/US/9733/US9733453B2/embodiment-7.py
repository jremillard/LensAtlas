"""US9733453B2/embodiment-7: miniature camera lens, 6 elements, 4.68 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.68 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.284, None),  # 1: stop
    (2.0, 0.738, (1.544, 55.9)),
    (36.837, 0.14, None),
    (-31.746, 0.24, (1.64, 23.3)),
    (4.809, 0.333, None),  # 5
    (28.928, 0.495, (1.544, 55.9)),
    (12.073, 0.146, None),
    (4.229, 0.644, (1.544, 55.9)),
    (-28.503, 0.5, None),
    (-1.187, 0.484, (1.544, 55.9)),  # 10
    (-1.582, 0.052, None),
    (1.325, 0.75, (1.535, 55.7)),
    (1.14, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.601, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1973, 6.3571e-04, -1.4676e-03, -2.5802e-03, -1.4041e-03, 1.2142e-03, -1.957e-03, 0.0),
    3: (3.0, -4.0532e-02, 2.1186e-02, -2.2903e-02, 5.776e-03, -1.2432e-03, -5.1327e-04, 0.0),
    4: (-30.0, -4.512e-02, 6.674e-02, -2.7739e-02, -1.6472e-02, 2.2957e-02, -6.5631e-03, 0.0),
    5: (-30.0, 2.003e-02, 3.0872e-02, -9.8569e-04, -2.5071e-02, 2.305e-02, -4.4402e-03, 0.0),
    6: (-30.0, -3.7173e-02, -2.8189e-02, 4.6865e-02, -5.3475e-02, 2.3943e-02, 0.0, 0.0),
    7: (3.0, -8.5224e-02, -4.2549e-03, 4.537e-03, -2.1764e-03, 3.11e-03, 0.0, 0.0),
    8: (-1.023, -6.9897e-02, -1.2751e-02, -3.7431e-03, 1.5888e-04, 1.067e-03, 1.4605e-03, -6.7243e-04),
    9: (-1.0, -2.5438e-03, -1.9929e-02, -1.793e-05, 2.2881e-03, -6.0729e-04, 3.5287e-05, 0.0),
    10: (-7.8961, -7.4898e-02, -2.213e-03, 1.6766e-02, -4.1846e-03, -1.0196e-05, 9.032e-05, -4.4949e-06),
    11: (-0.61896, 2.4552e-02, -1.9238e-02, 6.5577e-03, 1.4095e-03, -2.1251e-04, -1.3304e-04, 2.0793e-05),
    12: (-6.3599, -9.1022e-02, 2.4757e-02, -1.1218e-02, 3.8341e-03, -6.9667e-04, 6.6076e-05, -2.7209e-06),
    13: (-3.8954, -4.6369e-02, 1.1186e-02, -2.6734e-03, 4.653e-04, -5.1885e-05, 3.3063e-06, -9.0921e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733453B2/embodiment-7")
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
