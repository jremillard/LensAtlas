"""Folded mirror tele lens for a phone camera, 21.384 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00058079, 9.0322e-05, -1.4149e-05, 1.4255e-06, -9.3374e-08, 4.0455e-09, -1.1199e-10, 1.7917e-12, -1.2534e-14),
    2: (0.0, -0.00090589, 8.2078e-05, -1.0066e-05, 9.0967e-07, -4.9543e-08, 1.6261e-09, -2.994e-11, 2.4697e-13, 0.0),
    4: (-0.10961, -0.00055024, 0.00016376, -1.8114e-05, 1.1253e-06, -4.0355e-08, 8.6027e-10, -1.0734e-11, 9.3909e-14, -6.9475e-16),
    5: (-0.095538, -0.00011009, 4.2789e-05, -4.7317e-06, 2.7834e-07, -9.5512e-09, 1.9827e-10, -2.4533e-12, 1.9526e-14, -1.2049e-16),
    6: (-0.10961, -0.00055024, 0.00016376, -1.8114e-05, 1.1253e-06, -4.0355e-08, 8.6027e-10, -1.0734e-11, 9.3909e-14, -6.9475e-16),
    7: (0.0, -0.00090589, 8.2078e-05, -1.0066e-05, 9.0967e-07, -4.9543e-08, 1.6261e-09, -2.994e-11, 2.4697e-13, 0.0),
    8: (-1.5064, 0.00086533, -0.0041759, 0.0055843, -0.0044789, 0.0022182, -0.00067735, 0.00012366, -1.2432e-05, 5.4315e-07),
    9: (0.0, -0.00090589, 8.2078e-05, -1.0066e-05, 9.0967e-07, -4.9543e-08, 1.6261e-09, -2.994e-11, 2.4697e-13, 0.0),
    10: (0.0, -0.035216, -0.15217, 0.45657, -0.77265, 0.73377, -0.40625, 0.12903, -0.02167, 0.001489),
    11: (0.0, -0.11553, -0.031943, 0.094861, -0.12803, 0.09127, -0.038888, 0.010021, -0.0014514, 9.3397e-05),
    12: (0.0, -0.00074161, -0.37707, 0.68505, -0.58939, 0.27766, -0.073236, 0.010088, -0.00054614, -3.5235e-06),
    13: (0.0, 0.055303, -0.35384, 0.58312, -0.48864, 0.24124, -0.073488, 0.013603, -0.0014047, 6.214e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.22592, 2.729, 1.5444),  # 1
    (-65.36814, -0.038, None),
    (INF, 1.663, None),
    (-10.54716, 0.637, 1.5444),
    (-12.7411, -0.637, "mirror"),  # 5
    (-10.54716, -1.625, None),
    (-65.36814, -2.366, 1.5444),
    (-6.52935, 2.366, "mirror"),
    (-65.36814, 2.347, None),
    (3.60256, 0.437, 1.5346),  # 10
    (2.47703, 0.111, None),
    (6.46578, 0.371, 1.5346),
    (5.00895, 0.6, None),
    (INF, 0.21, 1.5168),
    (INF, 0.188, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11372220B2/embodiment-3")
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
out["f3"] = focal_length(build(ROWS[9:13], first=10))
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
