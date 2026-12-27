"""US9348113B2/table-6: miniature camera lens, 7 elements, 4.572 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.572 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.33354, None),  # 1: stop
    (2.15728, 0.600257, (1.565, 58)),
    (7.95102, 0.580328, None),
    (-4.57617, 0.23, (1.64, 23.3)),
    (26.12977, 0.096215, None),  # 5
    (6.53034, 0.536917, (1.565, 58)),
    (-23.5826, 0.170061, None),
    (2.58441, 0.302053, (1.65, 21.4)),
    (2.9022, 0.695806, None),
    (17.31457, 0.552455, (1.584, 40.5)),  # 10
    (-2.57945, 0.526363, None),
    (-2.38582, 0.354906, (1.65, 21.4)),
    (-4.47565, 0.200051, None),
    (-3.19504, 0.352119, (1.565, 58)),
    (7.98292, 0.3, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.135729, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.04929, 3.99752e-03, -3.43914e-05, 3.06709e-03, -1.92345e-03, 0.0, 0.0),
    3: (18.763452, -2.65753e-03, -5.82241e-03, 3.81493e-03, -3.58015e-03, 0.0, 0.0),
    4: (-3.146052, -5.38259e-04, -3.27978e-03, 2.08987e-03, -1.95683e-03, 0.0, 0.0),
    5: (50.0, 4.2648e-04, 7.15484e-03, -1.24014e-03, 1.58148e-03, 0.0, 0.0),
    6: (11.511117, -1.12976e-02, -1.05403e-02, -1.67228e-03, 5.97801e-04, 0.0, 0.0),
    7: (-50.0, -5.06681e-03, -8.71238e-03, -1.30073e-03, -1.51067e-04, 0.0, 0.0),
    8: (-8.387968, -4.77471e-03, -1.13776e-03, -3.79868e-05, -5.94383e-05, 0.0, 0.0),
    9: (-10.084497, -9.45197e-03, -2.5239e-04, -6.25262e-05, -3.28088e-05, -4.45309e-06, -2.11574e-06),
    10: (-21.814536, -1.89927e-02, 1.40796e-03, -6.62896e-04, -5.77386e-05, 0.0, 0.0),
    11: (-1.977364, 2.12693e-03, 8.09418e-04, 1.73159e-04, 6.40561e-06, -1.80035e-06, -6.35294e-07),
    12: (-0.189956, 1.37038e-02, -1.0134e-03, 8.89894e-05, 4.68212e-05, 4.24385e-06, -6.87562e-07),
    13: (-0.012338, 3.06638e-03, -5.02083e-04, -4.41194e-05, -9.4804e-07, 3.32117e-07, 7.72687e-08),
    14: (-0.236608, 2.49475e-03, 4.46483e-04, 2.61112e-05, 1.3921e-06, 2.96859e-08, -9.92819e-09),
    15: (-49.681093, -4.17639e-03, -8.87102e-04, 3.25266e-05, -4.51219e-08, -2.85078e-08, 6.5101e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348113B2/table-6")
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
