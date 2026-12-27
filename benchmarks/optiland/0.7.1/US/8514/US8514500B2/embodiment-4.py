"""US8514500B2/embodiment-4: miniature camera lens, 5 elements, 4.28 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.28 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.49057, 0.571, (1.544, 55.9)),  # 1
    (-20.4749, -0.04, None),
    (INF, 0.067, None),  # 3: stop
    (-36.3636, 0.25, (1.64, 23.3)),
    (5.7318, 0.806, None),  # 5
    (-0.69813, 0.25, (1.64, 23.3)),
    (-0.9426, 0.05, None),
    (1.56153, 0.515, (1.544, 55.9)),
    (1.51937, 0.225, None),
    (18.3193, 1.173, (1.535, 56.3)),  # 10
    (-16.3399, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.365, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.14628, 8.74161e-03, -4.41489e-02, -2.56715e-02, -1.6274e-01, 1.06815e-01, -1.66917e-01, 1.37499e-01),
    2: (2.0, -1.58894e-01, 2.85836e-02, 4.13849e-02, -7.20484e-02, -3.66919e-02, -2.05971e-02, 9.68582e-02),
    4: (2.0, 1.0772e-02, 1.13794e-01, 6.73538e-02, -9.21614e-03, 7.96501e-02, -1.89329e-02, -2.18201e-02),
    5: (-17.0848, 1.41569e-01, 4.2215e-02, 4.64074e-02, -1.13712e-02, -1.23555e-02, 2.66116e-01, -9.75143e-02),
    6: (-3.75679, -4.69421e-01, 3.89737e-01, 1.18511e-01, -1.11534e-01, -3.56704e-01, 7.31592e-01, -5.05161e-01),
    7: (-1.39911, -4.16308e-02, 2.46055e-02, 1.1576e-01, 7.4532e-02, -4.51605e-02, -5.2121e-02, 2.37105e-02),
    8: (-16.8907, -1.19029e-01, 2.21455e-02, -6.52836e-03, -7.34246e-05, -1.54276e-04, 3.71103e-04, 0.0),
    9: (-6.04694, -7.59055e-02, 2.37867e-02, -7.29591e-03, 1.0423e-03, 3.12225e-05, -2.92266e-05, 0.0),
    10: (-1.0, -1.39717e-02, 4.08687e-03, -1.82157e-04, -7.50202e-05, -1.79268e-06, 0.0, 0.0),
    11: (-1.0, -2.71239e-02, 3.73318e-04, 7.28919e-04, -1.94383e-05, -1.09546e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-4")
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
