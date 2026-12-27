"""US9958645B2/embodiment-2: miniature camera lens, 6 elements, 3.53 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.53 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.564, 0.391, (1.545, 56.1)),  # 1
    (78.281, -0.02, None),
    (INF, 0.075, None),  # 3: stop
    (18.203, 0.23, (1.639, 23.5)),
    (2.96, 0.228, None),  # 5
    (6.266, 0.322, (1.545, 56.1)),
    (36.976, 0.37, None),
    (-5.438, 0.3, (1.583, 30.2)),
    (-83.186, 0.04, None),
    (2.242, 0.389, (1.545, 56.1)),  # 10
    (3.127, 0.246, None),
    (1.646, 0.699, (1.545, 56.1)),
    (1.395, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.379, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0785, -1.1918e-02, -3.4464e-02, -9.2771e-02, -2.6483e-01, 4.2102e-01, -3.2555e-01, 0.0),
    2: (85.421, -2.582e-01, 6.163e-01, -1.2454e+00, 1.4727e+00, -1.5247e+00, 8.4326e-01, 0.0),
    4: (90.0, -2.3981e-01, 1.1541e+00, -2.261e+00, 3.1711e+00, -2.8064e+00, 1.1431e+00, 0.0),
    5: (2.9755, -1.1345e-01, 6.2592e-01, -1.1332e+00, 1.5105e+00, -1.2453e+00, 4.5845e-01, 0.0),
    6: (-89.073, -1.0505e-01, -9.6008e-02, 4.8815e-01, -1.3705e+00, 1.8478e+00, -7.43e-01, 0.0),
    7: (-62.534, -1.1132e-01, 1.2061e-01, -6.8426e-01, 1.4338e+00, -1.7759e+00, 1.1494e+00, -1.9169e-01),
    8: (6.1752, -1.2241e-01, 6.5707e-01, -1.3153e+00, 1.3493e+00, -8.1369e-01, 2.0261e-01, 0.0),
    9: (-6.9513, -2.1946e-01, 4.1721e-01, -3.6929e-01, 1.5239e-01, -2.39e-02, -1.2691e-03, 5.0553e-04),
    10: (-0.2033, 3.1397e-02, -2.0519e-01, 1.9237e-01, -1.2613e-01, 5.4157e-02, -1.2873e-02, 1.2447e-03),
    11: (-31.928, 2.3391e-01, -2.9611e-01, 1.8614e-01, -7.5545e-02, 1.9162e-02, -2.7365e-03, 1.6592e-04),
    12: (-1.5105, -2.9324e-01, 1.702e-01, -7.3522e-02, 2.0737e-02, -3.4094e-03, 2.9683e-04, -1.0615e-05),
    13: (-1.0356, -2.5211e-01, 1.2727e-01, -5.1738e-02, 1.3225e-02, -1.9784e-03, 1.5942e-04, -5.3393e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958645B2/embodiment-2")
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
