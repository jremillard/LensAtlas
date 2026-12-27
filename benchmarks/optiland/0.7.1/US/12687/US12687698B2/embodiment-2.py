"""US12687698B2/embodiment-2: miniature camera lens, 8 elements, 1.51 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.51 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.6162, 0.824, (1.611, 55.8)),  # 1
    (3.5211, 2.213, None),
    (16.1276, 0.6, (1.62, 60.3)),
    (2.5608, 2.958, None),
    (-1.5482, 0.383, (1.544, 56)),  # 5
    (-1.76, 0.0, None),
    (INF, 0.03, None),
    (2.8358, 1.309, (1.773, 49.5)),
    (55.5556, 1.235, None),
    (INF, -0.023, None),  # 10: stop
    (5.3893, 0.288, (1.669, 19.5)),
    (1.9322, 0.029, (1.485, 53.2)),
    (1.7278, 1.303, (1.544, 56)),
    (-1.7224, -0.3, None),
    (INF, 0.333, None),  # 15
    (-13.4957, 0.281, (1.639, 23.5)),
    (3.6713, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-0.743086, 1.1436432e-04, -1.6669375e-05, 7.2240792e-07, -1.1502149e-08, 7.0890199e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.1227, -2.628674e-04, -4.5807474e-05, -9.6693873e-06, 1.8357176e-07, -5.7654776e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-81.3972, -9.1083622e-04, 2.0724335e-04, -3.438346e-05, -9.7031904e-08, 2.1844449e-07, -8.3097711e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.0705059, -1.7918539e-03, 6.9245038e-04, 4.1843877e-05, -1.9722915e-05, -5.9979239e-06, 6.4439682e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-4.46318, -8.6496508e-02, 9.3339632e-02, -7.7044469e-02, 5.5358632e-02, -3.1014957e-02, 1.2602252e-02, -3.5262168e-03, 6.3853067e-04, -6.7082676e-05, 3.0979415e-06, 0.0),
    6: (-5.76325, -7.3768699e-02, 7.9042988e-02, -6.415594e-02, 4.642935e-02, -2.6380331e-02, 1.0912047e-02, -3.1276654e-03, 5.8884117e-04, -6.6916128e-05, 3.8379097e-06, -6.3290573e-08),
    8: (0.0, 3.4037623e-03, -6.1955315e-03, 5.8821656e-03, -3.9057014e-03, 1.6769439e-03, -4.576503e-04, 7.0589781e-05, -5.0879209e-06, 0.0, 0.0, 0.0),
    9: (0.0, -7.5841415e-03, 8.5188363e-03, -5.6365564e-03, 2.2011556e-03, -4.0271132e-04, -9.1474141e-05, 4.4425974e-05, -4.470725e-06, 0.0, 0.0, 0.0),
    11: (0.537115, -1.0417357e-02, -9.7916374e-03, 3.9859936e-03, -1.6091532e-02, 7.0675838e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-28.1449, 4.230495e-01, -1.4235976e+00, 4.7863109e+00, -1.3137366e+01, 2.7854575e+01, -4.1987502e+01, 4.0343165e+01, -2.158053e+01, 4.8409773e+00, 0.0, 0.0),
    13: (-0.0411595, -1.4710056e-01, -4.6439734e-01, 4.9022352e+00, -2.2461605e+01, 6.5353865e+01, -1.1834081e+02, 1.2626903e+02, -7.2158817e+01, 1.6984141e+01, 0.0, 0.0),
    14: (-19.6134, -4.1598882e-01, 1.2806596e+00, -3.553317e+00, 7.0867697e+00, -9.8995223e+00, 9.3439865e+00, -5.6616169e+00, 1.984367e+00, -3.0597155e-01, 0.0, 0.0),
    16: (-85.5684, -2.1073351e-01, 3.5106066e-01, -8.2158986e-01, 1.1069874e+00, -6.6878409e-01, -3.067282e-01, 7.9186267e-01, -4.9581238e-01, 1.0922437e-01, 0.0, 0.0),
    17: (-13.0855, -2.0985065e-01, 2.9127945e-01, -4.7427381e-01, 6.1004775e-01, -5.7285183e-01, 3.6765034e-01, -1.5046171e-01, 3.4984069e-02, -3.4839944e-03, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687698B2/embodiment-2")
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
