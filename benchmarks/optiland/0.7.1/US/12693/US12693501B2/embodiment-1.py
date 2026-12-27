"""US12693501B2/embodiment-1: miniature camera lens, 9 elements, 8.987 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.987 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.109, 0.375, (1.5441, 56.115)),  # 1
    (4.683, 0.114, None),
    (5.028, 0.53, (1.5441, 56.115)),
    (5.933, 0.453, None),
    (INF, -0.176, None),  # 5: stop
    (4.412, 1.1, (1.5441, 56.115)),
    (-34.243, 0.088, None),
    (8.771, 0.401, (1.6714, 19.238)),
    (4.762, 1.048, None),
    (-1345.83, 0.541, (1.5441, 56.115)),  # 10
    (-15.529, 0.256, None),
    (-12.837, 0.36, (1.6714, 19.238)),
    (-22.805, 0.484, None),
    (-11.935, 0.484, (1.5441, 56.115)),
    (38.092, 0.115, None),  # 15
    (4.069, 1.116, (1.6142, 25.592)),
    (9.796, 0.992, None),
    (7.208, 1.179, (1.5343, 55.656)),
    (2.981, 0.923, None),
    (INF, 0.21, (1.5168, 64.198)),  # 20
    (INF, 0.608, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.73631625, -3.49203e-03, -1.46e-05, -9.1096e-04, 7.64164e-04, -3.2464e-04, 7.96e-05, -1.13e-05, 8.73e-07, -2.84e-08),
    2: (-21.9373411, 1.7960042e-02, -1.358408e-02, 2.296169e-03, 1.785936e-03, -1.32741e-03, 4.09292e-04, -6.8e-05, 5.97e-06, -2.18e-07),
    3: (-4.82806387, 9.72049e-04, -4.89612e-03, -1.65178e-03, 3.331635e-03, -1.78936e-03, 5.05191e-04, -8.1e-05, 6.99e-06, -2.53e-07),
    4: (-27.2946133, 1.042508e-02, -1.001746e-02, 3.072705e-03, -6.58e-06, -3.7176e-04, 1.43965e-04, -2.66e-05, 2.51e-06, -9.75e-08),
    6: (-17.7223629, 2.4913186e-02, -1.157453e-02, 3.828548e-03, -5.2954e-04, -1.6232e-04, 9.95e-05, -2.18e-05, 2.32e-06, -9.83e-08),
    7: (0.0, 3.897095e-03, -3.76908e-03, 1.525124e-03, -2.1656e-04, -1.0372e-04, 6.24e-05, -1.43e-05, 1.6e-06, -7.08e-08),
    8: (0.0, -7.94072e-03, -1.97959e-03, 2.43883e-03, -1.16305e-03, 3.66463e-04, -7.85e-05, 1.09e-05, -8.93e-07, 3.25e-08),
    9: (-7.07456584, -2.64713e-03, 2.115591e-03, -1.65867e-03, 1.462115e-03, -7.7839e-04, 2.49377e-04, -4.74e-05, 4.93e-06, -2.17e-07),
    10: (0.0, -1.088077e-02, 9.814701e-03, -7.57e-03, 3.596104e-03, -1.11216e-03, 2.26e-04, -2.88e-05, 2.09e-06, -6.62e-08),
    11: (0.0, -1.905597e-02, 2.2897942e-02, -1.483811e-02, 5.708634e-03, -1.40959e-03, 2.2767e-04, -2.32e-05, 1.34e-06, -3.38e-08),
    12: (0.0, -5.04494e-03, 9.990015e-03, -6.44325e-03, 2.222412e-03, -4.6193e-04, 5.99e-05, -4.73e-06, 2.05e-07, -3.68e-09),
    13: (0.0, 6.274881e-03, -7.81405e-03, 3.680245e-03, -1.13935e-03, 2.46527e-04, -3.6e-05, 3.35e-06, -1.78e-07, 4.1e-09),
    14: (8.881064865, 1.0274068e-02, -1.57695e-02, 7.967405e-03, -2.29339e-03, 4.0919e-04, -4.61e-05, 3.22e-06, -1.3e-07, 2.31e-09),
    15: (0.0, -4.438022e-02, 1.4389246e-02, -3.33367e-03, 5.75485e-04, -8.35e-05, 9.73e-06, -7.55e-07, 3.25e-08, -5.8e-10),
    16: (-12.6810085, -2.050428e-02, 1.0408361e-02, -3.47344e-03, 7.13713e-04, -9.91e-05, 9.26e-06, -5.54e-07, 1.9e-08, -2.82e-10),
    17: (-3.82893572, -2.74562e-03, 2.19047e-04, -1.9987e-04, 3.56e-05, -3.56e-06, 2.3e-07, -9.33e-09, 2.12e-10, -2.01e-12),
    18: (-3.84290426, -3.141246e-02, 4.398901e-03, -6.2866e-04, 6.94e-05, -4.82e-06, 2.05e-07, -5.24e-09, 7.41e-11, -4.47e-13),
    19: (-5.59985148, -1.332077e-02, 1.738185e-03, -1.9266e-04, 1.51e-05, -7.62e-07, 2.43e-08, -4.75e-10, 5.19e-12, -2.43e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693501B2/embodiment-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 19, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[18:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
