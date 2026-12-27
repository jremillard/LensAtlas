"""US8743479B2/embodiment-7: miniature camera lens, 5 elements, 2.76 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.76 / 2.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.72357, 0.379, (1.544, 55.9)),  # 1
    (-7.8125, -0.017, None),
    (INF, 0.147, None),  # 3: stop
    (5.2999, 0.24, (1.64, 23.3)),
    (1.58265, 0.157, None),  # 5
    (-100.0, 0.375, (1.544, 55.9)),
    (-1.33848, 0.245, None),
    (-0.63587, 0.275, (1.544, 55.9)),
    (-0.66448, 0.295, None),
    (1.72414, 0.405, (1.544, 55.9)),  # 10
    (0.78032, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.207214, -2.04377e-02, -3.47507e-01, 7.97644e-01, -1.07089e+00, -1.24967e+00, 8.55354e-02, 0.0),
    2: (-1.0, -1.9992e-01, 2.15283e-01, -9.1755e-01, 4.64852e-01, -3.72653e-01, -1.22678e-01, 0.0),
    4: (-10.5787, -5.47173e-01, 9.68458e-01, -2.11538e+00, 4.80822e-01, 1.38045e-02, 7.8492e-02, 0.0),
    5: (-13.4923, -1.53771e-01, 3.32675e-01, -9.42427e-01, -1.93871e-01, 5.23414e-02, -4.25562e-02, 0.0),
    6: (-1.0, -2.54038e-01, 1.9133e-01, 1.10843e+00, -6.2298e-01, -1.72301e+00, 2.95975e+00, -1.81801e+00),
    7: (1.11071, 7.30263e-03, 7.00038e-02, 3.01046e-01, 1.4483e+00, -3.88056e-01, 1.26691e-01, 0.0),
    8: (-2.19413, 2.83419e-01, -5.27284e-01, 1.47985e+00, -1.4489e+00, 2.272e-01, 4.14911e-01, -3.81991e-01),
    9: (-0.961997, 6.57009e-01, -3.93664e-01, 1.35337e-01, 2.41219e-01, -1.02196e-01, -1.50636e-01, 3.89541e-02),
    10: (-18.6983, -2.57238e-01, 9.73731e-02, -5.04063e-02, 1.16528e-02, 8.7503e-03, 3.79956e-04, -1.66161e-03),
    11: (-6.08172, -1.65239e-01, 7.60823e-02, -3.18367e-02, 6.52849e-03, -8.13336e-04, 1.11721e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743479B2/embodiment-7")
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
