"""US11125978B2/embodiment-7: wide-angle lens, 7 elements, 5.1 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.1 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.712, 0.371, (1.64, 34)),  # 1
    (-5.633, 0.239, None),
    (3.957, 0.681, (1.603, 57)),
    (10.71, 0.218, None),
    (INF, 0.342, None),  # 5: stop
    (-36.547, 0.84, (1.6, 60)),
    (-4.554, -0.327, None),
    (INF, 0.655, None),
    (-4.417, 0.306, (1.708, 20.8)),
    (-9.858, 0.442, None),  # 10
    (-10.451, 0.607, (1.62, 42.6)),
    (8.247, 0.175, None),
    (2.153, 0.957, (1.6, 60)),
    (-20.2, 1.162, None),
    (-100.0, 0.45, (1.6, 60)),  # 15
    (2.432, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-46.949, 2.0038e-03, 6.3731e-03, -4.6364e-03, 1.8555e-03, -4.7107e-04, 7.7552e-05, -7.9999e-06, 4.6895e-07, -1.1869e-08),
    2: (-60.714, 1.6827e-02, -3.6538e-03, 9.2361e-04, -7.7216e-04, 5.3855e-04, -2.0018e-04, 4.1328e-05, -4.5258e-06, 2.0675e-07),
    3: (-0.58801, 2.6787e-02, -3.0425e-02, 2.6765e-02, -2.1467e-02, 1.3279e-02, -5.6716e-03, 1.5297e-03, -2.3145e-04, 1.4845e-05),
    4: (0.3781, -7.1413e-03, -2.4075e-03, 1.1643e-03, 7.699e-04, -2.7571e-03, 2.6328e-03, -1.1968e-03, 2.6316e-04, -2.2407e-05),
    6: (-1.0, -1.2051e-02, -1.9732e-02, 4.9946e-02, -9.2015e-02, 1.0299e-01, -7.2926e-02, 3.1878e-02, -7.998e-03, 8.7529e-04),
    7: (2.2314, -1.6065e-02, -4.929e-02, 1.0617e-01, -1.4772e-01, 1.3257e-01, -7.6311e-02, 2.6954e-02, -5.3271e-03, 4.5036e-04),
    9: (1.3037, -2.8785e-02, -4.6099e-02, 2.871e-02, 2.6321e-02, -5.1806e-02, 3.7551e-02, -1.4925e-02, 3.1909e-03, -2.8334e-04),
    10: (-4.8886, 1.0092e-02, -5.9513e-02, 5.0981e-02, -2.315e-02, 5.4116e-03, -2.1084e-04, -2.3228e-04, 5.9302e-05, -4.6357e-06),
    11: (-18.591, 2.7e-02, -1.3192e-02, -1.0533e-03, 3.6216e-03, -1.8179e-03, 4.9098e-04, -7.9213e-05, 7.1352e-06, -2.7284e-07),
    12: (-3.0232, -1.0111e-01, 5.1763e-02, -2.3583e-02, 7.7322e-03, -1.6636e-03, 2.3476e-04, -2.126e-05, 1.1254e-06, -2.6382e-08),
    13: (-6.4532, -2.6526e-03, 4.1481e-03, -3.5347e-03, 9.6995e-04, -1.5387e-04, 1.5377e-05, -9.3515e-07, 3.1319e-08, -4.4165e-10),
    14: (0.0, 5.5474e-02, -1.7348e-02, 2.6376e-03, -2.337e-04, 1.0875e-05, -4.2276e-08, -2.414e-08, 1.2021e-09, -1.9294e-11),
    15: (-90.0, -6.2671e-02, 9.797e-03, -1.5243e-04, -1.1847e-04, 1.5794e-05, -9.839e-07, 3.3853e-08, -6.2092e-10, 4.7573e-12),
    16: (-0.97025, -7.7654e-02, 1.7419e-02, -2.8548e-03, 3.2143e-04, -2.4156e-05, 1.1731e-06, -3.5017e-08, 5.812e-10, -4.0949e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125978B2/embodiment-7")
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
