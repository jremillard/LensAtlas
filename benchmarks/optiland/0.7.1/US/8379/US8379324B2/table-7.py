"""US8379324B2/table-7: miniature camera lens, 5 elements, 4.17 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.17 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.74982, 0.624, (1.544, 55.9)),  # 1
    (-14.7791, 0.009, None),
    (INF, 0.115, None),  # 3: stop
    (-4.3908, 0.264, (1.634, 23.8)),
    (-18.7617, 0.498, None),  # 5
    (-2.31749, 0.377, (1.634, 23.8)),
    (-15.3933, 0.306, None),
    (6.249, 1.044, (1.544, 55.9)),
    (-1.11469, 0.52, None),
    (-0.99384, 0.345, (1.544, 55.9)),  # 10
    (-18.4502, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.913257, 1.27045e-02, 2.74654e-02, -5.04598e-02, 4.25743e-02, -3.36572e-02, 5.15176e-03, 0.0),
    2: (-1.0, -2.06057e-02, 4.93646e-02, -7.1099e-02, -4.72814e-02, 1.18791e-01, -5.35846e-02, 0.0),
    4: (-10.0, -2.61372e-02, 1.6126e-01, -3.05703e-01, 2.36214e-01, -1.07113e-01, 8.38942e-02, 0.0),
    5: (-1.0, -5.10255e-02, 6.96161e-02, -1.51333e-01, 3.38989e-02, 3.27215e-02, 4.06116e-03, 0.0),
    6: (3.0, -3.17271e-01, 7.92072e-02, -1.06057e-01, 1.6311e-01, -2.50721e-02, 5.01624e-04, 0.0),
    7: (-1.0, -3.00743e-01, 2.10175e-01, -1.19082e-01, 7.13337e-02, -6.43791e-03, -3.75455e-03, 0.0),
    8: (-1.0, -1.40069e-01, 7.09015e-02, 9.38216e-03, -1.91191e-02, 6.46984e-03, -7.85642e-04, 0.0),
    9: (-0.764055, 9.05594e-02, -3.18076e-02, 3.56283e-02, -1.10176e-02, 1.19316e-03, -2.86394e-05, 0.0),
    10: (-2.00233, 1.13331e-01, -4.23894e-02, 7.60914e-03, -6.7267e-04, 5.38167e-05, -4.10511e-06, -3.29942e-08),
    11: (-1.0, 3.46905e-02, -1.64984e-02, 2.07772e-03, 1.74151e-05, -2.14689e-05, -1.76468e-06, 4.02907e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8379324B2/table-7")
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
