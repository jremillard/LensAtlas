"""US11143845B2/embodiment-4: miniature camera lens, 7 elements, 6.01 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.01 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.68, None),  # 1: stop
    (1.738, 0.797, (1.545, 56.1)),
    (4.576, 0.168, None),
    (37.144, 0.28, (1.669, 19.4)),
    (6.25, 0.222, None),  # 5
    (INF, -0.061, None),
    (4.114, 0.44, (1.544, 56)),
    (6.928, 0.365, None),
    (-121.9, 0.35, (1.669, 19.4)),
    (14.573, 0.267, None),  # 10
    (6.286, 0.36, (1.544, 56)),
    (30.377, 0.9, None),
    (-14.828, 0.644, (1.669, 19.4)),
    (-7.701, 0.216, None),
    (-2.396, 0.42, (1.534, 55.9)),  # 15
    (-159.293, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.412, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2057, -8.0745e-03, 1.411e-02, -2.786e-02, 2.7686e-02, -1.5869e-02, 4.6371e-03, -5.8363e-04, 0.0, 0.0),
    3: (6.1713, -5.2494e-03, 1.4616e-02, -8.7352e-03, -5.8828e-03, 5.9538e-03, -4.0579e-04, 0.0, 0.0, 0.0),
    4: (-90.0, 1.2842e-02, 4.7014e-02, -4.9218e-02, 2.532e-02, -2.6404e-03, 0.0, 0.0, 0.0, 0.0),
    5: (0.78783, -7.8017e-03, 1.0607e-01, -1.3202e-01, 1.2454e-01, -6.2999e-02, 1.9535e-02, -6.4261e-04, 0.0, 0.0),
    7: (0.0, -6.1471e-02, 4.2607e-02, -3.0532e-02, 1.4431e-02, -7.3116e-03, 7.5476e-03, -1.8854e-03, 0.0, 0.0),
    8: (0.0, -6.2267e-02, 6.2188e-02, -1.2751e-01, 1.328e-01, -8.5091e-02, 2.8257e-02, -3.4895e-03, 0.0, 0.0),
    9: (-90.0, -1.0147e-01, 5.5487e-02, -8.2028e-02, 4.9103e-02, -2.2737e-02, 4.2393e-03, 0.0, 0.0, 0.0),
    10: (-1.0, -1.1751e-01, 6.5978e-02, -3.9067e-02, 5.569e-03, 3.17e-03, -7.0298e-04, 0.0, 0.0, 0.0),
    11: (-1.0, -9.4673e-02, 1.8219e-02, 1.0365e-02, -1.1303e-02, 3.9457e-03, -6.9982e-04, 4.8383e-05, 0.0, 0.0),
    12: (-90.0, -3.4467e-02, -1.2442e-02, 2.3075e-02, -1.0447e-02, 2.1957e-03, -2.2146e-04, 8.4173e-06, 0.0, 0.0),
    13: (-1.0, -2.7939e-02, -2.1874e-02, 1.3568e-02, -4.5427e-03, 1.0714e-03, -1.6149e-04, 1.4298e-05, -6.7518e-07, 1.3095e-08),
    14: (-20.847, -1.6578e-02, -2.1025e-02, 1.0483e-02, -2.4324e-03, 2.9325e-04, -1.2278e-05, -8.0755e-07, 9.5412e-08, -2.52e-09),
    15: (-0.94975, -8.4415e-03, 9.3405e-03, -4.5718e-03, 1.4827e-03, -2.7245e-04, 2.9032e-05, -1.7931e-06, 5.9585e-08, -8.2307e-10),
    16: (-78.614, -3.237e-02, 1.8596e-02, -6.9037e-03, 1.4814e-03, -1.9694e-04, 1.6446e-05, -8.3552e-07, 2.3474e-08, -2.7828e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11143845B2/embodiment-4")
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
