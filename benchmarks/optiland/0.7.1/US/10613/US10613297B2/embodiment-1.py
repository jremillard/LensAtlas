"""US10613297B2/embodiment-1: miniature camera lens, 6 elements, 4.41 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.41 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.351, None),  # 1: stop
    (2.031, 0.79, (1.545, 56.1)),
    (237.357, 0.057, None),
    (2943.776, 0.236, (1.671, 19.5)),
    (6.414, 0.391, None),  # 5
    (21.229, 0.591, (1.66, 20.4)),
    (24.268, 0.252, None),
    (-4.387, 0.8, (1.545, 56.1)),
    (-1.687, 0.082, None),
    (2.758, 0.35, (1.614, 26)),  # 10
    (1.742, 0.667, None),
    (5.609, 0.506, (1.534, 55.9)),
    (1.907, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.432, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11567, -1.6681e-03, 7.459e-03, -2.2226e-02, 2.0623e-02, -8.1586e-03, 3.1279e-13, 0.0),
    3: (-87.665, -1.1017e-01, 1.4093e-01, 1.2063e-02, -1.7029e-01, 1.235e-01, -2.7943e-02, -1.0571e-13),
    4: (-17.407, -1.6455e-01, 2.812e-01, -1.3012e-01, -9.641e-02, 1.0771e-01, -2.5877e-02, 0.0),
    5: (-90.0, -6.9721e-02, 1.4858e-01, -1.5243e-01, 7.9337e-02, -3.4837e-02, 1.1198e-02, 0.0),
    6: (83.881, -1.1408e-01, 5.9835e-02, -1.8407e-01, 3.1091e-01, -3.2126e-01, 1.6818e-01, -3.2259e-02),
    7: (-90.0, -8.2824e-02, 5.9401e-02, -1.0404e-01, 1.0669e-01, -6.6209e-02, 2.4288e-02, -3.4514e-03),
    8: (2.6067, -2.2639e-02, 4.8714e-02, -5.067e-02, 1.6653e-02, 2.7159e-03, -1.3858e-03, 0.0),
    9: (-1.0521, 1.58e-02, 2.3033e-02, -3.8647e-02, 3.0152e-02, -1.3342e-02, 3.3593e-03, -3.6032e-04),
    10: (-0.62891, -9.3542e-02, 2.5342e-02, -2.1378e-02, 1.043e-02, -2.8925e-03, 3.1413e-04, 0.0),
    11: (-1.3523, -1.1382e-01, 3.3023e-02, -9.1089e-03, 1.8807e-03, -2.3455e-04, 1.5012e-05, -3.6967e-07),
    12: (-6.4215, -1.2427e-01, 2.0065e-02, 4.1174e-03, -1.8409e-03, 2.5931e-04, -1.6533e-05, 4.0036e-07),
    13: (-0.98756, -1.5426e-01, 5.2976e-02, -1.5602e-02, 3.2528e-03, -4.2921e-04, 3.1143e-05, -9.2537e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10613297B2/embodiment-1")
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
