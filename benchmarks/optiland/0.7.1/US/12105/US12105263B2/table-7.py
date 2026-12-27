"""US12105263B2/table-7: wide-angle lens, 7 elements, 2.85 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.049, None),  # 1: stop
    (3.291, 0.588, (1.545, 55.912)),
    (11.453, 0.086, None),
    (3.477, 0.262, (1.661, 20.412)),
    (2.609, 0.119, None),  # 5
    (9.503, 0.58, (1.545, 55.912)),
    (-32.209, 0.14, None),
    (-10.577, 0.21, (1.545, 55.912)),
    (-3.305, 0.1, None),
    (4.337, 0.349, (1.661, 20.412)),  # 10
    (35.939, 0.166, None),
    (75.9, 0.32, (1.545, 55.912)),
    (-5.395, 0.692, None),
    (10.811, 0.307, (1.545, 55.912)),
    (1.992, 0.252, None),  # 15
    (INF, 0.11, (1.517, 64.167)),
    (INF, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.1818, 8.8349e-02, -8.2926e-01, -1.9333e+00, 8.7787e+01, -6.7125e+02, 2.536e+03, -5.2692e+03, 5.7619e+03, -2.5959e+03),
    3: (-36.528, -2.9974e-02, -1.2735e+00, 1.009e+01, -4.2477e+01, 1.133e+02, -1.9323e+02, 2.0208e+02, -1.1711e+02, 2.8629e+01),
    4: (-71.015, 2.9795e-02, -3.0955e-01, -1.1077e+00, 9.4899e+00, -2.5688e+01, 3.6354e+01, -2.9043e+01, 1.2526e+01, -2.3e+00),
    5: (-15.477, -1.6818e-01, 1.2667e+00, -5.579e+00, 1.4062e+01, -2.1711e+01, 2.0849e+01, -1.2259e+01, 4.0808e+00, -5.9497e-01),
    6: (27.722, -1.0599e-01, 2.19e-01, 6.4241e-01, -4.0119e+00, 8.6757e+00, -1.0213e+01, 6.8232e+00, -2.4122e+00, 3.4937e-01),
    7: (50.675, 1.9866e-01, -2.413e+00, 7.6221e+00, -1.2995e+01, 1.3432e+01, -8.6536e+00, 3.3581e+00, -7.0664e-01, 6.0932e-02),
    8: (32.011, 1.8566e-01, -1.8231e+00, 5.2038e+00, -7.5706e+00, 6.2625e+00, -2.8955e+00, 6.2398e-01, -7.6184e-03, -1.297e-02),
    9: (-76.348, -2.9148e-01, 7.295e-01, -3.3202e-01, -1.3223e+00, 2.4762e+00, -1.9408e+00, 7.9832e-01, -1.679e-01, 1.4125e-02),
    10: (-84.102, -1.14e-01, 5.9421e-01, -9.7562e-01, 9.0882e-01, -6.3199e-01, 3.4966e-01, -1.3449e-01, 2.9493e-02, -2.6986e-03),
    11: (92.956, -1.5207e-01, -9.7906e-02, 6.2413e-01, -8.7387e-01, 6.5521e-01, -2.9284e-01, 7.7688e-02, -1.1293e-02, 6.94e-04),
    12: (99.0, 1.078e-01, -9.7006e-01, 1.6967e+00, -1.3813e+00, 6.347e-01, -1.7502e-01, 2.8812e-02, -2.6181e-03, 1.0133e-04),
    13: (-17.418, 1.7862e-01, -7.2877e-01, 1.0946e+00, -8.098e-01, 3.4044e-01, -8.5774e-02, 1.2863e-02, -1.0606e-03, 3.7066e-05),
    14: (12.218, -3.8187e-01, 2.5237e-01, -8.2429e-02, 9.1322e-03, 2.3425e-03, -9.4595e-04, 1.3444e-04, -8.9902e-06, 2.3574e-07),
    15: (-2.2028, -3.2067e-01, 2.5739e-01, -1.209e-01, 3.5707e-02, -6.7495e-03, 8.0988e-04, -5.9396e-05, 2.4203e-06, -4.1885e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12105263B2/table-7")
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
