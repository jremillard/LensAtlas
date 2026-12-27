"""US12693501B2/embodiment-2: miniature camera lens, 9 elements, 8.807 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.807 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.097, 0.371, (1.5441, 56.115)),  # 1
    (4.681, 0.102, None),
    (4.942, 0.536, (1.5441, 56.115)),
    (5.885, 0.46, None),
    (INF, -0.176, None),  # 5: stop
    (4.447, 1.056, (1.5441, 56.115)),
    (-40.453, 0.05, None),
    (8.108, 0.41, (1.68061, 18.453)),
    (4.695, 1.06, None),
    (321.194, 0.533, (1.5441, 56.115)),  # 10
    (-16.241, 0.237, None),
    (-13.149, 0.362, (1.6714, 19.238)),
    (-24.207, 0.46, None),
    (-12.231, 0.463, (1.5441, 56.115)),
    (64.492, 0.094, None),  # 15
    (4.067, 1.107, (1.5843, 28.227)),
    (9.813, 1.099, None),
    (7.776, 1.155, (1.5343, 55.656)),
    (2.977, 0.951, None),
    (INF, 0.21, (1.5168, 64.198)),  # 20
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.73929569, -3.24139e-03, -5.83e-05, -1.01695e-03, 8.35432e-04, -3.4691e-04, 8.33e-05, -1.16e-05, 8.69e-07, -2.73e-08),
    2: (-21.9236266, 1.8277834e-02, -1.356274e-02, 1.757179e-03, 2.317528e-03, -1.58639e-03, 4.82415e-04, -8.02e-05, 7.06e-06, -2.59e-07),
    3: (-4.81915361, 5.84374e-04, -4.42877e-03, -2.15866e-03, 3.740432e-03, -1.98526e-03, 5.60921e-04, -9.04e-05, 7.84e-06, -2.86e-07),
    4: (-27.6085424, 9.775604e-03, -9.33304e-03, 2.685253e-03, 1.68239e-04, -4.3554e-04, 1.60189e-04, -2.92e-05, 2.75e-06, -1.07e-07),
    6: (-17.7589185, 2.4286312e-02, -1.085488e-02, 3.332238e-03, -2.4693e-04, -2.8676e-04, 1.37128e-04, -2.89e-05, 3.06e-06, -1.32e-07),
    7: (0.0, 5.147401e-03, -5.57401e-03, 3.23821e-03, -1.21981e-03, 2.67597e-04, -2.43e-05, -2.03e-06, 6.3e-07, -3.9e-08),
    8: (0.0, -7.56163e-03, -2.9935e-03, 3.561486e-03, -1.92525e-03, 6.95928e-04, -1.694e-04, 2.65e-05, -2.39e-06, 9.47e-08),
    9: (-7.06770972, -2.75629e-03, 2.394002e-03, -1.89499e-03, 1.575236e-03, -8.1938e-04, 2.61298e-04, -4.98e-05, 5.23e-06, -2.32e-07),
    10: (0.0, -1.149469e-02, 1.0143262e-02, -7.75818e-03, 3.66823e-03, -1.1265e-03, 2.26395e-04, -2.85e-05, 2.05e-06, -6.38e-08),
    11: (0.0, -2.046338e-02, 2.4718521e-02, -1.622401e-02, 6.30992e-03, -1.56679e-03, 2.53171e-04, -2.57e-05, 1.48e-06, -3.72e-08),
    12: (0.0, -5.19751e-03, 1.1196214e-02, -7.55807e-03, 2.72382e-03, -5.9328e-04, 8.1e-05, -6.75e-06, 3.12e-07, -6.04e-09),
    13: (0.0, 6.462071e-03, -8.19803e-03, 3.777172e-03, -1.11746e-03, 2.30518e-04, -3.26e-05, 2.99e-06, -1.6e-07, 3.77e-09),
    14: (8.954524623, 1.2664422e-02, -1.880493e-02, 9.380201e-03, -2.63113e-03, 4.52428e-04, -4.86e-05, 3.22e-06, -1.22e-07, 2.03e-09),
    15: (0.0, -3.840225e-02, 1.0626537e-02, -1.83209e-03, 2.01131e-04, -2.45e-05, 3.86e-06, -3.97e-07, 2.03e-08, -4.01e-10),
    16: (-12.5444722, -2.067041e-02, 1.0629179e-02, -3.59402e-03, 7.49e-04, -1.06e-04, 1.01e-05, -6.23e-07, 2.2e-08, -3.38e-10),
    17: (-4.26581531, -2.98234e-03, 2.452e-04, -1.8101e-04, 2.9e-05, -2.49e-06, 1.31e-07, -4.11e-09, 6.78e-11, -3.92e-13),
    18: (-3.75547441, -3.236047e-02, 4.520248e-03, -6.4977e-04, 7.27e-05, -5.12e-06, 2.21e-07, -5.71e-09, 8.17e-11, -4.99e-13),
    19: (-5.80139299, -1.318734e-02, 1.725156e-03, -1.9078e-04, 1.47e-05, -7.34e-07, 2.33e-08, -4.56e-10, 5.03e-12, -2.39e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693501B2/embodiment-2")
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
