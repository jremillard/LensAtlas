"""US10209488B2/embodiment-6: wide-angle lens, 5 elements, 1.24 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.24 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.617, 0.7, (1.523, 52.3)),  # 1
    (-188.679, 0.415, None),
    (INF, 0.018, None),  # 3: stop
    (3.455, 0.641, (1.544, 56)),
    (-1.03, 0.046, None),  # 5
    (1.952, 0.18, (1.671, 19.5)),
    (1.267, 0.127, None),
    (-2.021, 0.599, (1.544, 56)),
    (-0.552, 0.032, None),
    (1.004, 0.28, (1.671, 19.5)),  # 10
    (0.46, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.161, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-26.875, 1.679e-01, -1.2648e-01, 8.7073e-02, -3.9032e-02, 1.0451e-02, -1.2674e-03, 0.0),
    2: (90.0, 8.1404e-01, -1.8227e+00, 5.931e+00, -1.2532e+01, 1.8492e+01, -1.1193e+01, 0.0),
    4: (-60.801, 7.5858e-02, 5.0361e-01, -7.055e+00, -6.7242e+00, 8.7018e+01, 0.0, 0.0),
    5: (0.5237, 1.6186e-01, -1.6381e+00, 1.4811e+01, -5.0887e+01, 5.1693e+01, 0.0, 0.0),
    6: (-70.829, 4.4655e-01, -6.8751e+00, 3.0289e+01, -6.4412e+01, 6.1708e+01, -2.189e+01, 0.0),
    7: (-1.4131, -8.2325e-03, -2.8394e+00, 1.0575e+01, -1.7446e+01, 1.267e+01, -3.2334e+00, 0.0),
    8: (-53.074, 5.9203e-01, -1.4661e-01, -2.3299e+00, 7.3833e+00, -1.0881e+01, 7.4923e+00, -1.9396e+00),
    9: (-2.6505, 3.3779e-01, -2.7496e+00, 9.1055e+00, -1.1948e+01, 7.5466e+00, -2.282e+00, 2.5757e-01),
    10: (-2.1384, -8.6282e-01, 1.3854e-01, 2.0877e+00, -4.2353e+00, 3.7713e+00, -1.5815e+00, 2.5215e-01),
    11: (-3.8944, -5.07e-01, 6.7721e-01, -5.9706e-01, 3.2284e-01, -1.0382e-01, 1.87e-02, -1.4929e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209488B2/embodiment-6")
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
