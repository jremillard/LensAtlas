"""Folded mirror tele lens for a phone camera, 12.359 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0023128, 0.00099785, -0.00070812, 0.00026363, -5.9215e-05, 8.1919e-06, -6.7009e-07, 2.9554e-08, -5.4158e-10),
    2: (0.0, -0.0039668, 0.0048032, -0.0020838, 0.00055695, -9.3398e-05, 9.7226e-06, -5.7624e-07, 1.6297e-08, -1.3571e-10),
    4: (0.0, -0.0046453, 0.0087778, -0.0038315, 0.0010587, -0.00019435, 2.3844e-05, -1.8738e-06, 8.5091e-08, -1.7036e-09),
    5: (0.0, -0.00095305, 0.00083228, -0.00028648, 5.966e-05, -8.2388e-06, 7.613e-07, -4.542e-08, 1.5734e-09, -2.3925e-11),
    6: (0.0, -0.0046453, 0.0087778, -0.0038315, 0.0010587, -0.00019435, 2.3844e-05, -1.8738e-06, 8.5091e-08, -1.7036e-09),
    7: (0.0, -0.0039668, 0.0048032, -0.0020838, 0.00055695, -9.3398e-05, 9.7226e-06, -5.7624e-07, 1.6297e-08, -1.3571e-10),
    8: (0.0, -0.0035413, -0.0048703, 0.012298, -0.014883, 0.010776, -0.0048282, 0.001306, -0.00019503, 1.236e-05),
    9: (0.0, -0.0039668, 0.0048032, -0.0020838, 0.00055695, -9.3398e-05, 9.7226e-06, -5.7624e-07, 1.6297e-08, -1.3571e-10),
    10: (0.0, 0.020491, 0.0051013, -0.021763, 0.04775, -0.060494, 0.047011, -0.02188, 0.0055649, -0.00059124),
    11: (0.0, 0.009516, -0.0079827, 0.012157, -0.012669, 0.0079079, -0.0029855, 0.00066168, -7.8531e-05, 3.8092e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.96099, 1.583, 1.5831),  # 1
    (-5.77066, -0.401, None),
    (INF, 0.928, None),
    (-4.16758, 0.8, 1.5831),
    (-8.97747, -0.8, "mirror"),  # 5
    (-4.16758, -0.526, None),
    (-5.77066, -1.306, 1.5831),
    (-6.31321, 1.306, "mirror"),
    (-5.77066, 1.8, None),
    (-1.80683, 1.0, 1.6895),  # 10
    (-3.15496, 0.3, None),
    (INF, 0.21, 1.5168),
    (INF, 0.831, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11428901B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f3"] = focal_length(build(ROWS[9:11], first=10))
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
